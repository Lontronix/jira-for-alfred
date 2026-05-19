# Jira for Alfred (Lonnie's Fork)

*Originally created by Caleb Evans*  
*Modified by Lonnie Gerol*  
*Released under the MIT license*

This is a customized version of [Jira for Alfred](https://github.com/caleb531/jira-for-alfred) with personalized keybindings and a starring feature.

## What's Different From the Original

This fork includes:

- **Custom keybindings** for copying issue information in different formats
- **Starring feature** - Star your frequently accessed issues to keep them at the top
- Modified output formats optimized for markdown workflows

## Installation

1. Download `Jira (Lonnie).alfredworkflow` from this repository
2. Double-click the workflow file to import it into Alfred
3. Configure your Jira credentials (see Configuration section below)

### Command Line Tools

If you are installing the workflow for the first time, you may be prompted to
install Apple's Command Line Tools. These developer tools are required
for the workflow to function.

<img src="screenshot-clt-installer.png" alt="Prompt to install Apple's Command Line Tools" width="461" />

## Configuration

In order to use the workflow, you must provide three bits of info:

1. The base URL of the Atlassian team (e.g.
   `https://yourcompany.atlassian.net`); any trailing slashes are ignored
2. The username of your Jira account
3. An access token for your Jira account ([*Atlassian account settings* > *Security* tab > **API tokens**][api-tokens])

You must input these configuration parameters when you first install the
workflow, and you can change them at any time in Alfred's workflow preferences.

[api-tokens]: https://id.atlassian.com/manage-profile/security/api-tokens

## Usage

### Searching for Issues

Type `jira` followed by your search term:

- **`jira`** (no query) - Shows starred issues at the top, followed by recently viewed issues
- **`jira ABC-123`** - Look up a specific issue by key
- **`jira login bug`** - Search for issues by summary text

### Keybindings

When an issue is selected, you can perform the following actions:

- **Enter** - Open issue in browser
- **Ctrl+Option** - Copy ticket ID (e.g., `NBS-1448`)
- **Ctrl+Cmd** - Copy issue summary in format: `[ABC-123] Issue Title`
- **Option+Cmd** - Copy issue URL
- **Cmd** - Copy as markdown link: `[[ABC-123] Issue Title](https://...)`
- **Cmd+Shift** - Toggle star ⭐ (add/remove issue from starred list)

### Starring Issues

Press **Cmd+Shift** on any issue to star it. Starred issues:
- Display with a ⭐ emoji before the title
- Appear at the top of the list when you type `jira` with no query
- Are sorted by most recently starred first
- Persist across Alfred restarts

Press **Cmd+Shift** again on a starred issue to unstar it.

**Storage:** Starred issues are stored locally in:
```
~/Library/Application Support/Alfred/Workflow Data/com.lontronix.jiraforalfred/starred_issues.json
```

### Restricting Searches to Specific Projects

You can optionally restrict your search to one or more projects using the
**Restrict to Projects** configuration option within the workflow's settings.

To use it, enter a comma-separated list of project keys (e.g. if you want
tickets like ABC-123 and DEF-234, then enter "ABC, DEF" into the field). If you
leave the field blank, then you get the default behavior of searching across all
projects your Jira account has access to.

### Viewing Recently-Worked-On Issues

If you do not pass a search query to the `jira` keyword, the workflow will
display your starred issues first, followed by your recently-worked-on issues.

### On-Premise Users

If you are an on-premise user using the 9.12.x LTS datacenter/server edition of
Jira, then enable the **Use Jira 9.12.x LTS** configuration option within the
workflow's settings. This should fix any errors with loading issues.

### Quicker Issue Lookup for Single-Project Setups

If you only have a single project for which you wish to look up issues, then
specify the project key in the **Prepend Number-Only Queries with Project Key**
configuration option within the workflow's settings. This will allow you to
specify number-only queries (e.g. `jira 123`), and the project key will
automatically be prepended (with a dash) to the number you specify.

For example, if you specify `PROJ` as your project key to prepend, then type
`jira 123` into Alfred, the issue `PROJ-123` will be retrieved.

## Original Project

This workflow is based on [Jira for Alfred](https://github.com/caleb531/jira-for-alfred) by Caleb Evans. For the original version with standard keybindings and no starring feature, visit the original repository.

## Disclaimer

This project is not affiliated with Atlassian, and the Jira icons used in this
project are property of Atlassian.
