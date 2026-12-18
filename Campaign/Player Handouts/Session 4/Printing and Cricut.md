---
type: production-reference
audience: gm
updated: 2026-11-21
---
# Session 4 Cards: Printing and Cricut

> [!important] Session 6 replacement
> Use the [[Campaign/Player Handouts/Session 6/Ponderer Empath - Duplex.pdf|four Empath cards]] for Jonah. Skip the old Telepath sheet in this historical pack. The other rewards and loans are unchanged.

Every finished card is **63 × 88 mm**, the RPG Cards setting **Poker EU, MtG - 63mm x 88mm**. The complete pack contains 15 cards: four for Ponderer, five optional reward feats, two couplers, and four grounding wraps.

## Fronts and backs on the same cardstock

[[Campaign/Player Handouts/Session 4/Cricut/Ready to Print/Session 4 Cards - Print and Cricut.zip|Complete Cricut print package]] contains the eight-page duplex PDF, one reusable Cricut upload, and instructions. Print on **four Letter sheets at 100%, flipping on the long edge**, then use the unchanged Ponderer cutting project for every sheet. The original decorative backs are restored.

[[Campaign/Player Handouts/Session 4/Cricut/Two-Sided/Two-Sided Cricut Setup|Complete setup instructions]] explain the shared cutting layout. The last sheet has three cards and a blank spare. The separate-piece files below remain available for other production methods.

## Print files

[[Campaign/Player Handouts/Session 4/Session 4 Cards - Duplex.pdf|Complete pack with icon backs: four Letter pages]] · [[Campaign/Player Handouts/Session 4/Ponderer Telepath - Duplex.pdf|Ponderer with icon backs: two Letter pages]]

For double-sided printing, choose **flip on the long edge** and print at 100%. Back positions are mirrored to match the fronts. Test the first front/back pair before printing the full pack to check your printer's alignment.


[[Campaign/Player Handouts/Session 4/Session 4 Cards.pdf|Complete pack: two Letter pages]] · [[Campaign/Player Handouts/Session 4/Ponderer Telepath.pdf|Ponderer's four cards only]]

For hand cutting, print the PDF at **Actual size / 100%**, with paper set to US Letter. Cut around each colored card boundary. The PDF is for hand cutting; the Cricut workflow below prints through Design Space to add its cut sensor marks.

## Cricut Explore: Print Then Cut

The PNGs are rendered directly at **609.6 pixels per inch**: 1512 × 2112 pixels per card and 3096 × 4296 pixels per sheet. Set their physical dimensions as described below after upload. The PDFs retain vector text and embedded fonts for printing and zooming.


Upload the PNG sheets below as **Flat Graphic / Print Then Cut** images. Preserve the transparent space outside the cards and the opaque white interiors. Sheets 1–3 contain four card shapes; sheet 4 contains three. Check that the cut preview shows the corresponding number of outer outlines.

| Upload | Contents |
| --- | --- |
| [[Campaign/Player Handouts/Session 4/Cricut/01 - Ponderer Telepath.png|01 - Ponderer Telepath.png]] | Dedication, Share Impression, DC and Award, Communication |
| [[Campaign/Player Handouts/Session 4/Cricut/02 - Reward Feats A.png|02 - Reward Feats A.png]] | Open Book, Familiar Fault, Steady Handoff, Working Acquaintance |
| [[Campaign/Player Handouts/Session 4/Cricut/03 - Rewards and Couplers.png|03 - Rewards and Couplers.png]] | Known Ground, two Overdrive Couplers, one Grounding Wrap |
| [[Campaign/Player Handouts/Session 4/Cricut/04 - Grounding Wraps.png|04 - Grounding Wraps.png]] | Three Grounding Wraps |

1. Add one sheet to the canvas. Lock its proportions and set its **width to 129 mm**, or **5.07874 inches**. Its height should read **179 mm / 7.04724 inches**. Each card will then be 63 × 88 mm, with 3 mm between cards.
2. Confirm **Print Then Cut**, choose your Explore machine, and select Letter paper. Each PNG is already a single printable layer with four card contours. Its layout is fixed within the image.
3. Select **Make** and print from Design Space with bleed enabled. In the printer dialog, use Letter, portrait, 100% scale, and one page per sheet; turn off borderless printing. Design Space supplies the sensor marks.
4. Place that printed sheet on the mat in the position shown by Design Space. Load the fine-point blade, choose the setting for your actual cardstock, and run the cut. These flat cards require a cutting pass.

Start with the Ponderer sheet and measure a cut card before printing the remaining sheets. The exported dimensions and contours have been checked digitally; printer scaling, registration, and cutting pressure need that physical check. Cricut's [Print Then Cut guide](https://help.cricut.com/hc/en-us/articles/360009387274-How-to-Print-Then-Cut-in-Design-Space) covers printing, sensor marks, bleed, and material setup.

### Individual cards and blank backings

The **Cricut/Individual Cards** folder contains one PNG per distinct card. Upload an individual image and set **width 63 mm / 2.48031 inches** with proportions locked; height should be **88 mm / 3.46457 inches**. Add copies as needed. Select several arranged individual cards and use **Attach** to retain their relative positions on the mat. See [Cricut's Attach instructions](https://help.cricut.com/hc/en-us/articles/360009380514-How-to-use-Attach-in-Design-Space).

For plain backing cards, upload [[Campaign/Player Handouts/Session 4/Cricut/Blank Card Backing - 63x88mm.svg|Blank Card Backing - 63x88mm.svg]], set it to **Basic Cut**, and confirm 63 × 88 mm. This is a blank shape for cutting unprinted stock. Printed handouts use the PNG workflow above for registered cuts.

### Icon backs for Cricut

Print and cut backs as separate pieces, then place them behind the fronts in the sleeves. Upload these sheets using the same **129 × 179 mm** dimensions:

[[Campaign/Player Handouts/Session 4/Cricut/Back Sheets/01 - Ponderer Telepath.png|Ponderer backs]] · [[Campaign/Player Handouts/Session 4/Cricut/Back Sheets/02 - Reward Feats A.png|Reward backs A]] · [[Campaign/Player Handouts/Session 4/Cricut/Back Sheets/03 - Rewards and Couplers.png|Rewards and coupler backs]] · [[Campaign/Player Handouts/Session 4/Cricut/Back Sheets/04 - Grounding Wraps.png|Grounding wrap backs]]

Individual backs are in **Cricut/Individual Backs**, named to match their fronts.

## Edit in RPG Cards

Open [RPG Cards](https://mephitrpg.github.io/rpg-cards/) and load the desired JSON file:

[[Campaign/Player Handouts/Session 4/Ponderer Telepath.json|Ponderer Telepath]] · [[Campaign/Player Handouts/Session 4/Minor Reward Feats.json|Minor Reward Feats]] · [[Campaign/Player Handouts/Session 4/Fresh-Breath Loans.json|Fresh-Breath Loans]] · [[Campaign/Player Handouts/Session 4/Session 4 Cards.json|Complete pack]]

Set **Poker EU, MtG - 63mm x 88mm**, double sided for matching icon backs, Letter paper, three rows and columns, 2 mm spacing, and 0 mm added bleed in both dimensions. Keep font auto-fit off. The deck file stores card content; confirm the size and page settings separately. Dense cards use 10 px body text, equivalent to 7.5 pt; the other cards use 11 px, equivalent to 8.25 pt.

[[Campaign/Player Handouts/Session 4/Session 4 Card Text|Readable card text]] contains the same mechanics. [[Campaign/GM Notes/Session 4 Rewards and Loans|GM award and encounter notes]] explains proposed distribution and equipment compatibility. Traits use the SF2e blue fill and cyan outline from the existing equipment and reward decks, with amber for Homebrew and Uncommon. The styling is included in each JSON deck. The body font in the saved exports is embedded Liberation Sans. Fronts show icons and action symbols where applicable; each reward card has **Reward Feat** at the left below its title. The saved HTML and Source folder support later regeneration. Rendering uses the [mephitrpg RPG Cards generator](https://github.com/mephitrpg/rpg-cards), with its MIT license included.
