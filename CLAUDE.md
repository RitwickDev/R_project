# CLAUDE.md - AI Assistant Guide for R_project

This document provides essential context for AI assistants working with this R-based data analysis repository.

## Repository Overview

**Project Type**: R Statistical Analysis & Data Visualization
**Primary Purpose**: Academic coursework for MATH2270 (Statistics/Data Science)
**Development Environment**: RStudio
**Language**: R (with R Markdown for reports)

## Project Structure

```
R_project/
├── .gitignore              # R-specific ignore patterns
├── R_project.Rproj         # RStudio project configuration
├── hello_world.R           # Example R script
├── MATH2270_Assignment_1_Turning_Tables.Rmd  # Main analysis notebook
└── CLAUDE.md               # This file
```

### File Types in This Repository

- **`.R` files**: Pure R scripts for data processing, functions, and analysis
- **`.Rmd` files**: R Markdown notebooks combining code, output, and narrative
- **`.Rproj` files**: RStudio project settings (do not modify unless requested)
- **Generated files** (ignored by git):
  - `.Rproj.user/` - RStudio user settings
  - `.Rhistory` - R command history
  - `.RData` - Saved workspace
  - `.Ruserdata` - User-specific data

## Key Dependencies

The project uses these R packages:
- **readxl**: Importing Excel spreadsheets
- **knitr**: Creating formatted tables and reports
- **ggplot2**: Data visualization (primary plotting library)

## Coding Conventions

### R Style Guidelines

Based on the RStudio project configuration and existing code:

1. **Indentation**: Use 2 spaces (not tabs)
2. **Encoding**: UTF-8
3. **Assignment Operator**: Use `<-` for assignment (R convention), not `=`
4. **Naming**:
   - Variables: snake_case or dot.case (e.g., `Economic_Indicator_G20`)
   - Functions: camelCase or snake_case
   - Be consistent with existing patterns in the file

### R Markdown Structure

R Markdown files follow this structure:

```r
---
title: "Report Title"
author: "Author Names"
subtitle: Optional Subtitle
output:
  html_notebook: default
---

## Section Header

Narrative text explaining the analysis.

```{r, echo = TRUE, warnings = FALSE}
# R code chunks
library(package)
```
```

**Key patterns in this project:**
- Setup chunk first (loading libraries)
- Data Description section (with sources)
- Read/Import Data section
- Code and Visualization section with detailed comments
- Annotations on plots explaining findings

### ggplot2 Visualization Pattern

The project uses a layered approach to building plots:

```r
# 1. Create plot object with data and aesthetics
plot_name <- ggplot(data, aes(x = var1, y = var2))

# 2. Add geometric layers
plot_name <- plot_name + geom_point(...)

# 3. Add themes and styling
plot_name <- plot_name + theme_minimal(...)

# 4. Add labels and titles
plot_name <- plot_name + labs(...)

# 5. Add annotations
plot_name <- plot_name + annotate(...)

# 6. Display
plot_name
```

## Development Workflow

### Working with R Files

1. **Before modifying**:
   - Read the entire file first
   - Understand the data flow and dependencies
   - Check if required packages are installed

2. **When adding code**:
   - Follow the existing commenting style
   - Add clear explanations for data transformations
   - Document data sources with URLs
   - Use meaningful variable names

3. **For visualizations**:
   - Build plots incrementally
   - Add clear axis labels and titles
   - Include source attributions
   - Use annotations to highlight key findings
   - Choose appropriate colors and themes

### Working with R Markdown

1. **Structure**:
   - Keep YAML header intact
   - Use clear section headers (##, ###)
   - Separate code chunks logically
   - Include narrative between chunks

2. **Code chunks**:
   - Set appropriate chunk options (echo, warnings, message)
   - Add comments within chunks
   - Keep chunks focused on single tasks
   - Use meaningful chunk labels

3. **Knitting**:
   - Test that documents knit without errors
   - Verify all paths are accessible
   - Check that visualizations render correctly

### File Paths

**Important**: This project currently uses Windows-style absolute paths:
```r
setwd("E:\\Data Visualization")
```

When modifying:
- Consider using relative paths for portability
- Use `here::here()` package for robust path handling
- Or use RStudio project-relative paths

## Git Workflow

### Branch Naming Convention

- Feature branches: `claude/claude-md-[session-id]`
- Always develop on designated Claude branches
- Never push directly to main without permission

### Commit Message Style

Based on repository history:
- Use descriptive, imperative mood messages
- Example: "Data Visualization I" (not "Added data viz")
- Focus on what the commit accomplishes

### Before Committing

1. **Check for sensitive data**: Never commit:
   - Raw data files (unless explicitly requested)
   - API keys or credentials
   - Large binary files
   - Personal file paths

2. **Verify files compile**:
   - R scripts should run without errors
   - R Markdown files should knit successfully

3. **Update documentation** if needed

## AI Assistant Best Practices

### When Reading Code

1. **Context First**:
   - Always read files before modifying
   - Understand the analysis objective
   - Check data sources and citations

2. **Respect Academic Integrity**:
   - This appears to be coursework
   - Provide guidance, not complete solutions
   - Explain concepts and approaches
   - Encourage understanding over copying

### When Writing Code

1. **Follow R Conventions**:
   - Use vectorized operations over loops
   - Leverage tidyverse patterns if appropriate
   - Comment complex transformations
   - Use meaningful variable names

2. **Data Visualization Standards**:
   - Always label axes clearly
   - Include units in labels
   - Add titles and subtitles
   - Credit data sources
   - Use colorblind-friendly palettes when possible
   - Add annotations to highlight insights

3. **Documentation**:
   - Add inline comments for complex logic
   - Document data transformations
   - Explain statistical methods used
   - Include interpretation of results

### When Debugging

1. **Common R Issues**:
   - Check for missing packages (`install.packages("package")`)
   - Verify working directory (`getwd()`)
   - Check data types (`str(data)`)
   - Look for NA values (`summary(data)`)
   - Verify column names match exactly (case-sensitive)

2. **R Markdown Issues**:
   - Ensure chunk options are correct
   - Check for unbalanced code fences
   - Verify all packages load in first chunk
   - Test chunks individually before knitting

### Avoid Over-Engineering

- Don't add unnecessary abstractions
- Keep analysis scripts linear and readable
- Don't create helper functions for one-time operations
- Prioritize clarity over cleverness
- Match the existing code complexity level

## Project-Specific Context

### Current Focus: Economic Data Analysis

The main assignment analyzes G20 economic indicators:
- **Dataset**: G7/G20 economic data (2015)
- **Key Variables**: GDP, Unemployment Rate
- **Visualization Type**: Scatter plot with regression line
- **Source**: German Federal Statistical Office (Destatis)

### Analysis Patterns

1. Import Excel data
2. Convert to data frame
3. Explore with `head()`, `summary()`, `str()`
4. Create ggplot visualizations
5. Add statistical overlays (lm trend lines)
6. Annotate with insights
7. Format for presentation

## Common Tasks

### Adding a New Analysis

```r
## New Analysis Section

Description of what this analysis shows.

```{r}
# Load additional packages if needed
library(package)

# Import or transform data
data <- read_excel("path/to/file.xlsx")

# Perform analysis
results <- analysis_function(data)

# Visualize
plot <- ggplot(data, aes(x, y)) + geom_point()
plot
```
```

### Adding a New Visualization

```r
# Create plot object
new_plot <- ggplot(data, aes(x = x_var, y = y_var))
new_plot <- new_plot + geom_point(aes(colour = grouping_var), size = 3)
new_plot <- new_plot + theme_minimal()
new_plot <- new_plot + labs(
  title = "Clear Title",
  subtitle = "Context",
  x = "X Label with Units",
  y = "Y Label with Units",
  caption = "Source: URL"
)
new_plot
```

## Resources for Understanding This Project

### R Language
- R uses `<-` for assignment
- Vectorized operations are preferred
- 1-indexed (not 0-indexed like Python)
- Use `?function_name` for help

### ggplot2 Grammar of Graphics
- `ggplot()`: Initialize plot with data
- `aes()`: Map variables to visual properties
- `geom_*()`: Add geometric layers
- `theme_*()`: Control appearance
- `labs()`: Add labels

### R Markdown
- Combines code, output, and text
- Knits to HTML, PDF, or Word
- Executes code in clean environment
- Each knit starts fresh (no preserved state)

## Troubleshooting

### "Object not found" errors
- Check variable names (case-sensitive)
- Ensure data is loaded
- Run chunks in order

### "Package not found" errors
```r
install.packages("package_name")
library(package_name)
```

### Path issues
- Use forward slashes `/` or double backslashes `\\`
- Consider project-relative paths
- Check working directory with `getwd()`

### Plot not showing
- Ensure last line of chunk is the plot object
- Check chunk options (`fig.show`, `fig.width`, etc.)
- Verify data has no NAs in plotted columns

## Version Information

**Last Updated**: 2026-01-03
**RStudio Config Version**: 1.0
**LaTeX Engine**: pdfLaTeX
**Weave Method**: Sweave

---

*This guide is maintained for AI assistants. Update it when project structure, conventions, or workflows change significantly.*
