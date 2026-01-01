# CLAUDE.md - AI Assistant Guide for R_project

**Last Updated:** 2026-01-01
**Project Type:** R/RStudio Data Analysis & Visualization
**Primary Purpose:** Academic coursework and data visualization

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Repository Structure](#repository-structure)
3. [Development Environment](#development-environment)
4. [Key Conventions](#key-conventions)
5. [Workflow Guidelines](#workflow-guidelines)
6. [Dependencies & Packages](#dependencies--packages)
7. [File Types & Purposes](#file-types--purposes)
8. [Git Workflow](#git-workflow)
9. [Common Tasks](#common-tasks)
10. [AI Assistant Guidelines](#ai-assistant-guidelines)

---

## Project Overview

This is an R-based data analysis and visualization project, primarily used for academic coursework (MATH2270). The repository contains R scripts, R Markdown documents for reproducible research, and data visualization assignments.

**Primary Technologies:**
- R programming language
- RStudio IDE
- R Markdown for literate programming
- ggplot2 for data visualization

**Current Focus:**
- Economic data analysis (G20/G7 countries)
- Data visualization using ggplot2
- Statistical analysis and reporting

---

## Repository Structure

```
R_project/
├── .git/                           # Git version control
├── .gitignore                      # R-specific gitignore patterns
├── R_project.Rproj                 # RStudio project configuration
├── hello_world.R                   # Simple R script (test file)
├── MATH2270_Assignment_1_Turning_Tables.Rmd  # Assignment R Markdown
└── CLAUDE.md                       # This file
```

### Expected Data Structure
- Excel files (`.xlsx`) for data import
- Data typically stored in local directories (referenced via `setwd()`)
- Output: HTML notebooks, plots, and visualizations

---

## Development Environment

### RStudio Project Settings
**File:** `R_project.Rproj`

```
Version: 1.0
Encoding: UTF-8
UseSpacesForTab: Yes
NumSpacesForTab: 2
```

**Key Settings:**
- **Indentation:** 2 spaces (not tabs)
- **Encoding:** UTF-8
- **Code indexing:** Enabled
- **LaTeX engine:** pdfLaTeX
- **Weave method:** Sweave

### Working Directory
- Projects use relative paths from project root
- `setwd()` may be used in scripts for absolute paths
- When collaborating, avoid hardcoded absolute paths

---

## Key Conventions

### R Code Style
1. **Indentation:** 2 spaces (as per RStudio project settings)
2. **Assignment:** Use `<-` for assignment (preferred over `=`)
3. **Naming:**
   - Variables: `snake_case` or `CamelCase` (be consistent within files)
   - Data frames: Often suffixed with description (e.g., `Economic_Indicator_G20`)
4. **Comments:** Use `#` for single-line comments

### R Markdown Conventions
1. **YAML Header:** Always include title, author, subtitle, and output format
2. **Code Chunks:** Use meaningful names when possible
3. **Echo Settings:** Set `echo = TRUE` for transparency in academic work
4. **Chunk Options:** Common options include `warnings = FALSE`, `message = FALSE`

### ggplot2 Visualization Pattern
```r
# 1. Create base plot object
plot_object <- ggplot(data, aes(x = var1, y = var2))

# 2. Add layers incrementally
plot_object <- plot_object + geom_point()
plot_object <- plot_object + theme_minimal()
plot_object <- plot_object + labs(title = "Title")

# 3. Display plot
plot_object
```

---

## Workflow Guidelines

### Starting a New Analysis
1. Open `R_project.Rproj` in RStudio
2. Create new `.R` or `.Rmd` file
3. Load required packages at the top
4. Set working directory if needed (avoid in .Rmd files)
5. Import data
6. Perform analysis
7. Document findings

### R Markdown Workflow
1. Write narrative text in markdown
2. Insert code chunks with Ctrl+Alt+I (Windows) or Cmd+Opt+I (Mac)
3. Run chunks individually during development
4. Knit entire document when ready (Ctrl+Shift+K)
5. Output formats: HTML notebook (default), PDF, Word

### Data Import Pattern
```r
library(readxl)
data <- read_excel("filename.xlsx")
data_frame <- as.data.frame(data)
```

---

## Dependencies & Packages

### Core Packages Used

| Package | Purpose | Import Method |
|---------|---------|---------------|
| `readxl` | Import Excel files | `library(readxl)` |
| `knitr` | Create formatted tables and reports | `library(knitr)` |
| `ggplot2` | Data visualization | `library(ggplot2)` |

### Package Management
- Packages loaded at beginning of scripts with `library()`
- Installation: `install.packages("package_name")`
- Check if installed: `require(package_name)` returns TRUE/FALSE

### Common Additional Packages (not yet used)
- `dplyr` - Data manipulation
- `tidyr` - Data tidying
- `stringr` - String operations
- `lubridate` - Date/time handling

---

## File Types & Purposes

### .Rproj Files
- RStudio project configuration
- Stores project-specific settings
- DO NOT EDIT manually unless necessary
- Ensures consistent environment across sessions

### .R Files
- Plain R scripts
- Can be sourced or run interactively
- `hello_world.R`: Simple test/example file

### .Rmd Files (R Markdown)
- Literate programming documents
- Combine narrative text (Markdown) with executable R code
- Knit to HTML, PDF, or Word documents
- Used for assignments and reproducible reports

### .gitignore Patterns
```
.Rproj.user     # RStudio user-specific settings
.Rhistory       # Command history
.RData          # Workspace data
.Ruserdata      # User data
```

---

## Git Workflow

### Branch Strategy
- **Development Branch:** `claude/claude-md-mjvpyhwtbdd3evmx-23072`
- All development happens on feature branches prefixed with `claude/`
- Branch names end with session ID for tracking

### Commit Practices
1. Write clear, descriptive commit messages
2. Group related changes in single commits
3. Avoid committing large data files
4. Commit message format:
   ```
   Brief summary (50 chars or less)

   More detailed explanation if needed
   ```

### Push Protocol
```bash
git push -u origin <branch-name>
```
- Always use `-u` flag for tracking
- Branch must start with `claude/` and end with matching session ID
- Retry with exponential backoff (2s, 4s, 8s, 16s) if network errors occur

### Recent Commits
```
93d4b1e - Data Visualization I
ee85d65 - first commit
314d21e - first commit
```

---

## Common Tasks

### Running R Scripts
```bash
# From command line
Rscript hello_world.R

# Or within R console
source("hello_world.R")
```

### Knitting R Markdown Documents
```r
# From R console
rmarkdown::render("MATH2270_Assignment_1_Turning_Tables.Rmd")

# Or use RStudio's Knit button
```

### Installing New Packages
```r
install.packages(c("package1", "package2"))
```

### Viewing Data
```r
head(dataframe)      # First 6 rows
tail(dataframe)      # Last 6 rows
str(dataframe)       # Structure
summary(dataframe)   # Summary statistics
```

---

## AI Assistant Guidelines

### When Working with This Repository

#### DO:
- Use 2-space indentation for R code
- Load all required packages at the beginning of scripts
- Document code with clear comments
- Test code chunks individually before knitting full documents
- Use `<-` for assignment in R code
- Create reproducible examples
- Follow existing naming conventions in files
- Check for package dependencies before running code
- Use relative paths when possible
- Add meaningful commit messages
- Develop on the `claude/` prefixed branch

#### DON'T:
- Don't use tabs for indentation (use 2 spaces)
- Don't hardcode absolute paths that won't work on other systems
- Don't commit large data files to Git
- Don't skip package loading statements
- Don't modify `.Rproj` file without good reason
- Don't use `=` for assignment (prefer `<-`)
- Don't commit `.Rhistory`, `.RData`, or `.Rproj.user` files
- Don't push to branches not prefixed with `claude/`
- Don't skip the `-u` flag when pushing new branches

### Understanding R Markdown Structure
1. **YAML Header** (lines 1-7): Metadata and output settings
2. **Narrative Sections**: Markdown text with headings
3. **Code Chunks**: Executable R code in ``` blocks
4. **Inline Code**: Use `` `r code` `` for inline R expressions

### Debugging Tips
1. Run code chunks individually to isolate errors
2. Check package installation with `installed.packages()`
3. Verify data import with `head()` and `str()`
4. Use `traceback()` after errors for stack trace
5. Check working directory with `getwd()`

### Code Review Checklist
- [ ] All required packages loaded at top
- [ ] Code uses 2-space indentation
- [ ] No hardcoded absolute paths
- [ ] Variable names are descriptive
- [ ] Comments explain complex logic
- [ ] R Markdown chunks have meaningful labels
- [ ] Plots have proper titles, labels, and captions
- [ ] Data sources are cited
- [ ] Code runs without errors
- [ ] Output is as expected

### Suggesting Improvements
When suggesting changes:
1. Explain the rationale clearly
2. Provide working code examples
3. Highlight any package requirements
4. Note performance implications if relevant
5. Maintain existing code style
6. Consider backwards compatibility

### Data Visualization Best Practices
Per the assignment code:
- Build plots incrementally (easier to debug)
- Use `theme_minimal()` for clean aesthetics
- Make titles and labels bold for clarity
- Position legends appropriately (`legend.position`)
- Add annotations for key insights
- Include data sources in captions
- Use appropriate color schemes
- Set `na.rm = TRUE` to handle missing data gracefully

### Academic Context
This is coursework (MATH2270), so:
- Code should be well-documented for learning purposes
- Set `echo = TRUE` to show code in output
- Include explanatory text in R Markdown
- Cite data sources properly
- Focus on clarity over cleverness
- Explain statistical methods used

---

## Quick Reference Commands

### R Console Essentials
```r
getwd()                    # Get working directory
setwd("/path/to/dir")      # Set working directory (avoid in .Rmd)
ls()                       # List objects in workspace
rm(list=ls())              # Clear workspace
help(function_name)        # Get help
?function_name             # Alternative help syntax
```

### Package Management
```r
install.packages("pkg")    # Install package
library(pkg)               # Load package
require(pkg)               # Load and return boolean
update.packages()          # Update all packages
```

### Data Inspection
```r
head(df)                   # First rows
tail(df)                   # Last rows
str(df)                    # Structure
summary(df)                # Summary stats
dim(df)                    # Dimensions
names(df)                  # Column names
```

---

## Project Evolution

### Version History
- **Initial Setup:** Basic R project structure created
- **Assignment 1:** Data Visualization (G20 economic indicators)
- **Current State:** Single assignment with visualization work

### Future Considerations
As this project grows, consider:
- Creating a `data/` directory for datasets
- Adding a `scripts/` directory for reusable R functions
- Creating a `reports/` directory for R Markdown outputs
- Adding a `README.md` for project documentation
- Implementing a proper data workflow (raw → processed → analysis)
- Using R packages like `here` for path management
- Adopting `renv` for package version management

---

## Troubleshooting

### Common Issues

**Issue: Package not found**
```r
Error: could not find function "function_name"
```
**Solution:** Install and load the required package
```r
install.packages("package_name")
library(package_name)
```

**Issue: Working directory problems**
```r
Error: cannot open file 'filename': No such file or directory
```
**Solution:** Check working directory and file path
```r
getwd()  # Check current directory
list.files()  # List files in current directory
```

**Issue: R Markdown won't knit**
- Check all code chunks run successfully individually
- Ensure all packages are installed
- Verify YAML header syntax
- Check for missing closing brackets/parentheses

**Issue: ggplot2 plots not displaying**
- In scripts, explicitly print the plot object: `print(plot_object)`
- In R Markdown, ensure plot object is on its own line at chunk end

---

## Contact & Resources

### Learning Resources
- [R for Data Science](https://r4ds.had.co.nz/) - Comprehensive R guide
- [R Markdown Guide](https://rmarkdown.rstudio.com/lesson-1.html) - Official documentation
- [ggplot2 Documentation](https://ggplot2.tidyverse.org/) - Visualization reference
- [RStudio Cheatsheets](https://www.rstudio.com/resources/cheatsheets/) - Quick references

### Getting Help
- `?function_name` - Built-in R help
- Stack Overflow - R community Q&A
- RStudio Community - Official forum
- Course instructor for MATH2270 specific questions

---

## Appendix: R Code Standards

### Function Documentation Template
```r
# Function: calculate_mean
# Purpose: Calculate the mean of a numeric vector
# Parameters:
#   - x: numeric vector
#   - na.rm: logical, whether to remove NA values
# Returns: numeric, the mean value
# Example: calculate_mean(c(1, 2, 3, NA), na.rm = TRUE)
calculate_mean <- function(x, na.rm = FALSE) {
  mean(x, na.rm = na.rm)
}
```

### ggplot2 Standard Template
```r
# Create visualization
plot <- ggplot(data, aes(x = x_var, y = y_var)) +
  geom_point(aes(color = group_var), size = 3) +
  geom_smooth(method = "lm", alpha = 0.15) +
  theme_minimal(base_size = 10) +
  labs(
    title = "Main Title",
    subtitle = "Subtitle",
    x = "X-axis Label",
    y = "Y-axis Label",
    caption = "Source: data source"
  ) +
  theme(
    plot.title = element_text(face = "bold"),
    legend.position = "right",
    legend.title = element_text(face = "bold")
  )

# Display plot
plot
```

---

**Document Status:** Active
**Maintained By:** AI Assistant (Claude)
**Review Frequency:** Update when project structure or conventions change
