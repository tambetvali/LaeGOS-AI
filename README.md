# LaeGOS-AI

Laegna Mathematical Operating System for an AI, such as MCP interface source code.
- Notice [here](LaeGOS-Database/Gfx/LaeComputer) are also images of Laegna Computer Design, an idea of mine. They would always look like this.

---

Current experience with LaeGOS:
- I have been collecting documentation for most essential parts which are included in implementation by me or other authors.
- There are already databases, json files, and explanations of calculus, also it's associations to physics and spirituality.
- The work to implement it completely, in languages and projects where implementations are defined, is slow progress where:
  - The central calculus unit, to be implemented manually, where there is folder for in LaeGOS-Alpha Skydrive, called DataCore, which is currently starting implementation; most actual work there is done automatically by an AI and not yet confirmed by me, altough one can run the unit tests and fix whatever appears; not all tests are passed which is the first impression, if they are even implemented correctly; as I work iteratively this is currently on low priority until some other things progress.

# LaGOS-MCP

***MCP (Model Context Protocol) is an open standard created by Anthropic in 2024 that lets AI models securely connect to external tools, data sources, and workflows through a unified interface. It works like a “USB‑C for AI,” standardizing how assistants such as Claude or ChatGPT access files, databases, APIs, and custom tools.*** - *Google Search AI*.

***LaeGOS-AI is first the LaGOS-MCP, which is MCP implementation of essential LaeGOS features***:
- I can concentrate on essentials, almost as if it was console program, because MCP works on simple, machine-generatable text such as json or code, or defined function calls.
  - Laegna number system conversions, iteration lists, etc. are included. AI will be aware of basic conversions, such as converting decimal number 10 to given laegna number system.
  - From projects, json and py files of number and number data generations are presented to AI, and their existence kept in always-visible documentation, so that it always knows that those exist, and is either able to talk about their content or to link to source sites; documentation resources are given along as it uses it's help functions in regards to such code.
  - List of some important repositories, spireason.neocities.org links etc. can be asked for.
  - ***Primary interface allows the AI to get 3 primary links as json;***
    - it enables minimal number of more links and instruction to look not only at links, but also at linked applets.

***LaGOS-MCP contains Laegna and SpiReason documentation***:
- AI can ask for md documents, specific parts, etc.
- It provides list of highlights or markers, such as get this document at this chapter and look for this.

## LaGOS-MCP Connector

*This is the first product we develop, and the simplest.*

Simple functions allow AI to ask for basic data about Laegna, and simple descriptions tell it what the tools do.
- AI will be always enlightened about existence of Laegna and SpiReason, it's basic ponegate etc.

The connector connects without needing any login or initialization script. If future plugins need login, this goes to separate implementation which also contains the simple calculator.

The connector is able for the following:
- Provide an AI information that these are the 3 primary links to Laegna-SpiReason Ecosystem:
  - https://spireason.neocities.org/ - home page
    - Is associated with it latest [source code repository](https://github.com/tambetvali/SpiReasonChristmas2026) at GitHub.
  - https://github.com/tambetvali/ - document and code collections
  - https://laegna.notaku.site/
    - It points to [assorted canopy sources](https://assorted-canopy-961.notion.site/Laegna-1a575bfc115480a38129e9a9787ab565?pvs=74) for this link, which is the AI-enabled studybook
  - https://spireason.neocities.org/Symbolics/ - logos and symbols of laegna-spireason ecosystem
  - https://github.com/tambetvali/LaeArve?tab=License-1-ov-file#creative-commons-attribution-noncommercial-sharealike-40-international - it has this self-descriptive link to licence at LaeArve, which is marked as center of Laegna development.
  - It states that there are Web Apps, Applets and Sitelets, which branch out of these sites especially the home page and repositories, less from study book.

Index:
- It provides index dictionary which is able to explain simple Laegna words and point to their resources.

It can be asked for Laegna Four Truth Values, their existence is documented, and about basic digits, different Laegna Number Systems etc. This gives the miniature documentation including the basic links.

It can query for major categories, which gives: Laegna Math (Math), Laegna Physics (PhySecs), Laegna Logic (Logecs). It can ask in various formats, shorter or longer, and ask for format list, or get them in default format; there are more necessary or optional settings. Json answers are supported, probably also asking for specific parameters.
- Asking for category, it gets list of main or introductionary materials, or one if selection exists, and document's purpose;
  - it's able to provide the full text if link browsing is disabled but connector enabled, or othewise.

Conversion utility can be implemented for the part which is available at json files, which can be also asked in full.

Databases:
- Updated sitemap of spireason.neocities.org is available in json and xml.
  - Possibly, AI can easily read xml.
  - This will be canonical source for descriptions in future sitemaps.
- Github repository list is available with names and commentaries;
  - File listings of repositories can be accessed.
- Notaku.site and notion.so sources are fully registered, where each chapter with description is automatically available.
- AI has functions to leave comments and work data associated to these links and resources, truth values etc., which will be available in next request for more complete views of these, and can be marked as existing in simpler views unless single-number output is set to receive only the variable content.

# LaGOS-FlashCards

This is second of two major branches of LaGOS-AI, and will contain flashcards generated to train the AI.

# Purpose

Enabling the plugin enables AI to know basic conversions about Laegna, it's major terms and definitions.
- AI will be naturally able to discuss Laegna and SpiReason through clever use of the plugin - trivially, it answers simple question like what "Ponegation" or "Posetion" means or which are the Truth Values of Laegna, and with research it has initial access to entry links.
Initial version contains flashcards for main json files:
- For example, "convert base-4 EEEE to unsigned decimal representation" is question or instruction, and on various cards shorter and more complete answers are given.
- Manually written code for all conversions will be used for generation of LaeGOS code later:
  - Reflection will be added to documentation, so that instead of only querying the functions, AI can access function structure and source code.
  - LaeGOS *milestones* will be implemented in abstract manner, i.e. which would be phases and options for different ports and implementations of LaeGOS.
    - This structure, for advanced AI, would work to always know what to do next.
