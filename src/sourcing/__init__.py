"""Sourcing stage - collect startup candidates from various sources."""
from typing import List
from abc import ABC, abstractmethod
from src.models import Startup
from src.logger import setup_logger, log_process_step

logger = setup_logger(__name__)


class SourceProvider(ABC):
    """Abstract base for sourcing providers."""
    
    @abstractmethod
    def search(self, query: str, limit: int = 15) -> List[Startup]:
        """Search for startups matching the query."""
        pass


class HackerNewsSource(SourceProvider):
    """Source startups from Hacker News 'Show HN' posts."""
    
    def search(self, query: str, limit: int = 15) -> List[Startup]:
        """
        Search HN for 'Show HN' posts matching query.
        Returns startups with recent traction signal.
        """
        import requests
        from bs4 import BeautifulSoup
        from datetime import datetime
        
        log_process_step("sourcing", "hn_search_started", {"query": query, "limit": limit})
        
        startups = []
        try:
            # Search HN for Show HN posts
            search_url = f"https://hn.algolia.com/api/v1/search?query=Show%20HN%20{query}&tags=story&hitsPerPage={limit*2}"
            
            response = requests.get(search_url, timeout=10)
            response.raise_for_status()
            
            results = response.json().get("hits", [])
            
            for hit in results[:limit]:
                try:
                    startup = Startup(
                        name=hit.get("title", "").replace("Show HN: ", "").strip(),
                        description=hit.get("title", ""),
                        website=hit.get("url", ""),
                        source="Hacker News",
                        freshness_signal=f"HN post with {hit.get('points', 0)} points",
                    )
                    startups.append(startup)
                    log_process_step("sourcing", "hn_startup_found", {
                        "name": startup.name,
                        "points": hit.get("points", 0)
                    })
                except Exception as e:
                    logger.warning(f"Error parsing HN result: {e}")
            
            logger.info(f"Found {len(startups)} startups from HN for query: {query}")
        except Exception as e:
            logger.error(f"Error searching Hacker News: {e}")
        
        return startups


class YCombinatorSource(SourceProvider):
    """Source startups from Y Combinator batch pages."""
    
    def search(self, query: str, limit: int = 15) -> List[Startup]:
        """
        Search YC by batch or keyword.
        Returns startups from recent batches.
        """
        import requests
        from bs4 import BeautifulSoup
        
        log_process_step("sourcing", "yc_search_started", {"query": query, "limit": limit})
        
        startups = []
        try:
            # Try to fetch from YC directory
            # YC doesn't have a great free API, so we'll scrape the directory
            url = "https://www.ycombinator.com/companies"
            
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, "html.parser")
            
            # Look for company listings (structure may vary)
            # This is a simplified example - YC structure changes
            companies = soup.find_all("div", class_="company")[:limit]
            
            for company_elem in companies:
                try:
                    name = company_elem.find("h3").text.strip() if company_elem.find("h3") else ""
                    description = company_elem.find("p").text.strip() if company_elem.find("p") else ""
                    link = company_elem.find("a")
                    website = link.get("href", "") if link else ""
                    
                    if name:
                        startup = Startup(
                            name=name,
                            description=description,
                            website=website,
                            source="Y Combinator",
                            freshness_signal="YC portfolio company"
                        )
                        startups.append(startup)
                        log_process_step("sourcing", "yc_startup_found", {"name": name})
                except Exception as e:
                    logger.warning(f"Error parsing YC result: {e}")
            
            logger.info(f"Found {len(startups)} startups from YC")
        except Exception as e:
            logger.error(f"Error searching Y Combinator: {e}")
            
        return startups


def collect_startups(query: str, sources: List[str] = None, limit_per_source: int = 10) -> List[Startup]:
    """
    Collect startups from specified sources.
    
    Args:
        query: Topic/keyword to search for
        sources: List of source names ("hacker_news", "yc")
        limit_per_source: Max startups per source
    
    Returns:
        List of Startup objects
    """
    if sources is None:
        sources = ["hacker_news", "yc"]
    
    log_process_step("sourcing", "collect_startups_started", {
        "query": query,
        "sources": sources,
        "limit_per_source": limit_per_source
    })
    
    all_startups = []
    
    source_map = {
        "hacker_news": HackerNewsSource(),
        "yc": YCombinatorSource(),
    }
    
    for source_name in sources:
        if source_name not in source_map:
            logger.warning(f"Unknown source: {source_name}")
            continue
        
        provider = source_map[source_name]
        startups = provider.search(query, limit=limit_per_source)
        all_startups.extend(startups)
    
    # Deduplicate by name
    seen = set()
    unique_startups = []
    for startup in all_startups:
        if startup.name.lower() not in seen:
            seen.add(startup.name.lower())
            unique_startups.append(startup)
    
    log_process_step("sourcing", "collect_startups_completed", {
        "total_found": len(unique_startups),
        "query": query
    })
    
    return unique_startups
