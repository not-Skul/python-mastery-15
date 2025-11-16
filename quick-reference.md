# Python Mastery 15-Day Quick Reference Guide

## 📋 Daily At-A-Glance Overview

| Day | Phase | Main Focus | Projects | Key Concepts |
|-----|-------|-----------|----------|--------------|
| 1-3 | Fundamentals | Core Python | 3 | Variables, functions, exceptions, files |
| 4-6 | Advanced | Design patterns | 3 | Decorators, generators, context managers, OOP |
| 7-9 | DSA & Web | Data + APIs | 2 | Data structures, web scraping, APIs |
| 10-12 | Practical | Real-world apps | 3 | Automation, testing, CLI tools |
| 13-15 | Advanced Deploy | Full-stack | 3 | Async, databases, deployment, packaging |

---

## 🎯 Project Quick Checklist

### Phase 1 (Fundamentals)
```
□ Day 1: Password Strength Checker
  ✓ Check password rules using dictionaries
  ✓ Return strength level
  ✓ Handle edge cases

□ Day 2: Word Frequency Analyzer  
  ✓ Read text files
  ✓ Count word frequencies
  ✓ Exception handling for file errors

□ Day 3: Calculator with Persistence
  ✓ Perform calculations
  ✓ Save history to JSON
  ✓ Load previous history
  ✓ Export to CSV
```

### Phase 2 (Advanced Concepts)
```
□ Day 4: Caching Decorator System
  ✓ Timer decorator
  ✓ LRU cache decorator
  ✓ Logging decorator
  ✓ Retry decorator with max attempts

□ Day 5: CSV Parser with Generators
  ✓ Generator for large file reading
  ✓ Context manager for resource handling
  ✓ Progress tracking
  ✓ Memory-efficient processing

□ Day 6: Configuration Manager (OOP)
  ✓ Load JSON/YAML configs
  ✓ Magic methods (__getitem__, __setitem__)
  ✓ Singleton pattern
  ✓ Validation system
```

### Phase 3 (DSA & Web)
```
□ Day 7: DSA Implementations
  ✓ Linked List from scratch
  ✓ Stack and Queue
  ✓ Solve 5 LeetCode problems
  ✓ Binary search implementation

□ Day 8: Quote Scraper
  ✓ Beautiful Soup web scraping
  ✓ SQLite database storage
  ✓ Query API endpoint
  ✓ Export to JSON/CSV

□ Day 9: GitHub Repository Analyzer
  ✓ GitHub API integration
  ✓ Language distribution analysis
  ✓ Trending repos detection
  ✓ API response caching
```

### Phase 4 (Practical)
```
□ Day 10: Smart File Organizer
  ✓ argparse CLI interface
  ✓ Organize by type/date/size
  ✓ Dry-run mode
  ✓ Undo capability

□ Day 11: Bulk PDF Processor
  ✓ Extract text from PDFs
  ✓ Merge/split files
  ✓ Batch processing
  ✓ Progress tracking

□ Day 12: Email Automation Tool
  ✓ Read CSV data
  ✓ Send bulk emails
  ✓ Full test suite (80%+ coverage)
  ✓ Type hints throughout
```

### Phase 5 (Advanced)
```
□ Day 13: Concurrent Downloader
  ✓ Multi-threaded downloads
  ✓ Progress tracking
  ✓ Retry logic
  ✓ Speed comparison (sync vs async)

□ Day 14: Task Manager Full-Stack
  ✓ Flask REST API
  ✓ SQLite database
  ✓ CRUD operations
  ✓ JWT authentication
  ✓ Deployed to Render/Railway

□ Day 15: Package & Documentation
  ✓ Convert to Python package
  ✓ Comprehensive README
  ✓ API documentation
  ✓ GitHub Pages deployment
```

---

## 💻 Terminal Commands & Git Workflow

### Initial Setup
```bash
# Create repository
git init python-mastery-15days
cd python-mastery-15days

# Create Python virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Create directory structure
mkdir Day_1_Fundamentals Day_4_Decorators Day_7_DSA_Web
mkdir Day_10_Automation Day_13_Advanced_Projects

# Initialize git
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### Daily Workflow
```bash
# Start your day
git status
git pull origin main

# After completing features
git add .
git commit -m "Day X: [phase] - [project description]"
# Examples:
# git commit -m "Day 1: fundamentals - password strength checker"
# git commit -m "Day 4: decorators - caching system with tests"

# Push to GitHub
git push origin main

# End of day check
git log --oneline -5  # See last 5 commits
```

### Code Quality Checks
```bash
# Format code
pip install black
black Day_X_*/

# Lint
pip install flake8
flake8 Day_X_*/ --max-line-length=100

# Type checking
pip install mypy
mypy Day_X_*/ --ignore-missing-imports

# Run tests
pip install pytest pytest-cov
pytest Day_X_*/tests/ -v --cov
```

---

## 📚 Free Resource Links

### Learning Platforms
- Real Python: https://realpython.com/
- GeeksforGeeks: https://www.geeksforgeeks.org/
- W3Schools: https://www.w3schools.com/python/
- freeCodeCamp (YouTube): https://www.youtube.com/c/freeCodeCamp

### Practice Platforms
- LeetCode (free tier): https://leetcode.com/
- HackerRank: https://www.hackerrank.com/
- Codewars: https://www.codewars.com/

### Documentation
- Python Docs: https://docs.python.org/3/
- Flask: https://flask.palletsprojects.com/
- SQLAlchemy: https://www.sqlalchemy.org/
- Pandas: https://pandas.pydata.org/

### Tools
- GitHub Desktop: https://desktop.github.com/
- Visual Studio Code: https://code.visualstudio.com/
- PyCharm Community: https://www.jetbrains.com/pycharm/

---

## 🔧 Python Packages Installation

### Essential Packages
```bash
# Web and APIs
pip install requests beautifulsoup4 selenium

# Data Processing
pip install pandas numpy

# Web Framework
pip install flask flask-cors

# Database
pip install sqlalchemy

# Testing
pip install pytest pytest-cov

# Code Quality
pip install black flake8 pylint mypy

# Utilities
pip install python-dotenv click argparse

# Async
pip install aiohttp asyncio

# Documentation
pip install sphinx
```

### Requirements.txt
```
requests==2.31.0
beautifulsoup4==4.12.0
selenium==4.10.0
pandas==2.0.0
flask==2.3.0
sqlalchemy==2.0.0
pytest==7.3.0
black==23.3.0
flake8==6.0.0
python-dotenv==1.0.0
aiohttp==3.8.0
click==8.1.0
```

---

## 💡 Code Templates & Snippets

### Main Script Template
```python
"""Module description."""
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main() -> None:
    """Main entry point."""
    logger.info("Starting application")
    try:
        # Your code here
        pass
    except Exception as e:
        logger.error(f"Error occurred: {e}")
        raise

if __name__ == "__main__":
    main()
```

### Class Template with Magic Methods
```python
"""Class template with OOP best practices."""

class MyClass:
    """Class description."""
    
    def __init__(self, name: str, value: int) -> None:
        """Initialize the class."""
        self.name = name
        self.value = value
    
    def __str__(self) -> str:
        """Return string representation."""
        return f"{self.__class__.__name__}(name={self.name}, value={self.value})"
    
    def __repr__(self) -> str:
        """Return developer-friendly representation."""
        return f"{self.__class__.__name__}({self.name!r}, {self.value!r})"
    
    def __eq__(self, other: object) -> bool:
        """Check equality."""
        if not isinstance(other, MyClass):
            return NotImplemented
        return self.name == other.name and self.value == other.value
```

### Decorator Template
```python
"""Decorator template."""
from functools import wraps
from typing import Any, Callable

def my_decorator(func: Callable) -> Callable:
    """Decorator description."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        """Wrapper function."""
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Finished {func.__name__}")
        return result
    return wrapper

@my_decorator
def example_function(x: int) -> int:
    """Example function."""
    return x * 2
```

### Test Template
```python
"""Test template using pytest."""
import pytest

class TestMyClass:
    """Test cases for MyClass."""
    
    @pytest.fixture
    def instance(self):
        """Create instance fixture."""
        from my_module import MyClass
        return MyClass("test", 42)
    
    def test_initialization(self, instance):
        """Test class initialization."""
        assert instance.name == "test"
        assert instance.value == 42
    
    def test_equality(self):
        """Test equality comparison."""
        from my_module import MyClass
        obj1 = MyClass("test", 42)
        obj2 = MyClass("test", 42)
        assert obj1 == obj2
    
    @pytest.mark.parametrize("input,expected", [
        (0, 0),
        (1, 1),
        (10, 100),
    ])
    def test_method(self, input, expected):
        """Test with multiple inputs."""
        assert my_function(input) == expected
```

### API Integration Template
```python
"""API integration template."""
import requests
from typing import Any, Dict

class APIClient:
    """Simple API client."""
    
    def __init__(self, base_url: str, api_key: str = "") -> None:
        """Initialize API client."""
        self.base_url = base_url
        self.api_key = api_key
    
    def get(self, endpoint: str, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """Make GET request."""
        headers = {"Authorization": f"Bearer {self.api_key}"} if self.api_key else {}
        url = f"{self.base_url}/{endpoint}"
        try:
            response = requests.get(url, params=params, headers=headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise APIError(f"Failed to fetch {endpoint}: {e}")

class APIError(Exception):
    """Custom API error."""
    pass
```

---

## 🎓 Learning Path Deep Dive

### Week 1 (Days 1-5): Foundation & Patterns
**Goal:** Master core Python + design patterns

| Day | Morning Focus | Afternoon Focus | Difficulty |
|-----|--------------|-----------------|-----------|
| 1 | Data types, control flow | File I/O, exceptions | ⭐ |
| 2 | Functions, parameters | Scope, exception handling | ⭐ |
| 3 | Collections deep dive | JSON/CSV operations | ⭐⭐ |
| 4 | Decorators basics | Advanced decorators | ⭐⭐ |
| 5 | Generators & iterators | Context managers | ⭐⭐⭐ |

### Week 2 (Days 6-10): Real-World Skills
**Goal:** Build practical applications

| Day | Morning Focus | Afternoon Focus | Difficulty |
|-----|--------------|-----------------|-----------|
| 6 | OOP advanced | Design patterns | ⭐⭐⭐ |
| 7 | DSA fundamentals | Algorithm problems | ⭐⭐⭐ |
| 8 | Web scraping | Data extraction | ⭐⭐ |
| 9 | API integration | Data processing | ⭐⭐⭐ |
| 10 | File automation | CLI development | ⭐⭐ |

### Week 3 (Days 11-15): Advanced & Deployment
**Goal:** Master async, testing, deployment

| Day | Morning Focus | Afternoon Focus | Difficulty |
|-----|--------------|-----------------|-----------|
| 11 | Batch processing | Automation | ⭐⭐ |
| 12 | Testing & quality | Code profiling | ⭐⭐⭐ |
| 13 | Async/await | Concurrency | ⭐⭐⭐⭐ |
| 14 | Databases | Full-stack app | ⭐⭐⭐⭐ |
| 15 | Packaging | Documentation | ⭐⭐ |

---

## ⚡ Performance Tips

### Code Optimization
```python
# ❌ Slow
result = []
for i in range(1000000):
    result.append(i * 2)

# ✅ Fast
result = [i * 2 for i in range(1000000)]
```

### Memory Efficiency
```python
# ❌ Memory heavy
data = [i for i in range(1000000)]
total = sum(data)

# ✅ Memory efficient
def data_generator():
    for i in range(1000000):
        yield i

total = sum(data_generator())
```

### Generator vs List
```python
# Use generators for:
# - Large datasets
# - Lazy evaluation
# - Infinite sequences

def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b
```

---

## 🐛 Debugging Tips

### Print Debugging
```python
def debug_var(var, name=""):
    print(f"[DEBUG] {name}: {var} (type: {type(var).__name__})")
```

### Using pdb
```python
import pdb

def problem_function():
    x = 10
    pdb.set_trace()  # Execution stops here
    return x * 2
```

### Logging Best Practices
```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)
logger.debug("Debug message")
logger.info("Info message")
logger.warning("Warning message")
logger.error("Error message")
```

---

## 📈 Expected Skill Progression

### Day 3 (End of Phase 1)
- ✅ Write basic Python scripts
- ✅ Handle files and exceptions
- ✅ Use collections effectively
- ✅ Create simple functions
- **Job Level:** Junior Python Developer (basics)

### Day 6 (End of Phase 2)
- ✅ Understand design patterns
- ✅ Use decorators and generators
- ✅ Write reusable code
- ✅ Apply OOP principles
- **Job Level:** Mid-level Python Developer (patterns)

### Day 9 (End of Phase 3)
- ✅ Solve DSA problems
- ✅ Integrate with APIs
- ✅ Web scraping
- ✅ Data processing
- **Job Level:** Senior Junior Python Developer (real-world)

### Day 12 (End of Phase 4)
- ✅ Write production code
- ✅ Test thoroughly
- ✅ Create CLI tools
- ✅ Automate workflows
- **Job Level:** Mid-level Python Developer (production-ready)

### Day 15 (End of Phase 5)
- ✅ Design full-stack applications
- ✅ Deploy to cloud
- ✅ Optimize performance
- ✅ Document professionally
- **Job Level:** Senior Python Developer (fluent & experienced)

---

## ⏰ Time Allocation

### Per Day (4-5 hours total)
- **10-15 min:** Review yesterday's code
- **90 min:** Morning session (learning)
- **15 min:** Break
- **90 min:** Continue morning session
- **60 min:** Lunch break
- **120 min:** Afternoon session (building)
- **15 min:** Break
- **45 min:** Testing, debugging, documentation
- **15 min:** Git commit and reflection

### Weekly
- **60 hours:** Coding and learning
- **5 hours:** Code review and refactoring
- **2 hours:** Reading documentation/blogs
- **3 hours:** Solving DSA problems

**Total: ~70 hours over 15 days**

---

## 🎁 Bonus Learning Resources

### YouTube Channels
- Corey Schafer: Python tutorials
- Tech With Tim: Project-based learning
- ArjanCodes: Advanced Python concepts

### Books (Free/Affordable)
- "Automate the Boring Stuff with Python" (Free online)
- "Python Crash Course" (Buy or borrow)
- "Fluent Python" (Advanced concepts)

### Communities
- r/learnprogramming on Reddit
- Python Discord servers
- Local Python meetups
- GitHub communities

---

## 🏆 Final Success Checklist

- [ ] 14+ projects completed and working
- [ ] 45+ GitHub commits with clear messages
- [ ] 80%+ test coverage on main projects
- [ ] All projects documented with README files
- [ ] Code follows PEP 8 style guide
- [ ] Type hints used consistently
- [ ] No uncommitted changes
- [ ] Projects deployed or deployable
- [ ] Portfolio website updated
- [ ] Ready to discuss projects in technical interviews

---

**Remember:** The goal is fluency, not just knowledge. Code daily, build real things, and push to GitHub. By day 15, you'll be amazed at how much you've built and learned.

Happy coding! 🚀
