# Uniclass terms deferred as not building-related

Date: 2026-12-28. Source: the first Uniclass 2015 coverage pass
(`reports/uniclass-coverage-1.md`), tables Ma, TE, Pr and EF.

These 339 WordNet lemmas name things Uniclass lists that SUMO does not
yet cover, but that are not building materials, supplies, components or
construction tools. Decision D7 (2026-12-28) keeps them out of this project.
They are recorded here, grouped by the SUMO domain they would most likely
belong to, as the subject of later work. Each one is a `deferred` row in
`curation.tsv`, which is the source of this list.

Only English words are listed: no Uniclass titles, codes or wording (the
Uniclass license forbids derivatives). The titles behind each word can be
regenerated locally into `local/gaps.tsv` with `tools/phase2.sh`.

Before any of these becomes a SUMO term, search for an existing term again
(AGENTS.md section 1): several probably exist under another name, such as
clock and furniture subclasses in `Mid-level-ontology.kif` or appliances in
`HouseholdAppliances.kif`.

## Furniture and furnishings (51)

armchair, armrest, backrest, baldachin, beanbag, bolster, camp bed,
card table, castor, coat rack, coffee table, commode, conference table,
console table, daybed, dining table, display case, divan, divider, drawer,
dresser, dressing table, duvet, easy chair, filing cabinet, folding chair,
footrest, footstool, futon, hassock, headboard, hospital bed, locker,
magazine rack, ottoman, pew, pigeonhole, quilt, rack, reading desk,
reception desk, rocking chair, settee, showcase, sideboard, stand, swag,
tapestry, throne, wardrobe, writing desk

## Household appliances and domestic items (37)

ashtray, bin, cleaner, cleaning equipment, conditioner, cooker, cooler,
crockery, decanter, dispenser, dustbin, dusting powder, freshener, fryer,
gas oven, griddle, hob, infrared lamp, lantern, mincer, napkin, peeler,
recycling bin, shampoo, shower curtain, slicer, soap dish, spittoon,
storm lamp, sunscreen, sweeper, tablecloth, trouser press, turntable,
vacuum flask, vaporizer, water cooler

## Sports, play and recreation (21)

backboard, balance beam, basketball hoop, cable car, chairlift,
climbing frame, exercise bike, goalpost, hoop, hurdle, piste, punch bag,
roundabout, sandpit, sports equipment, springboard, swing, tee, trainer,
trampoline, volleyball net

## Agriculture, horticulture and animals (24)

bait, bale, bonemeal, compost, corm, dovecote, feed, hedge trimmer,
herbicide, inoculant, insecticide, manure, organic fertilizer, oyster shell,
peat, planter, poultice, repellent, roost, sprig, terrarium, twine,
vermicide, window box

## Vehicles and transport (14)

buoy, cart, fender, fishplate, gangway, lorry, oil filter, paddle,
parking meter, pickup truck, signal, sleeper, torque converter, vessel

## Office, IT, audio and electronics (36)

card, cassette player, computer monitor, console, copyholder, corkboard,
decoder, desktop computer, digital camera, display, enlarger, film projector,
franking machine, graphic, headset, lense, marker, monitor, multiplexer,
nameplate, notice, pager, peripheral, photographic equipment, plaque, print,
projector, receiver, repeater, signage, simulator, slide projector, stencil,
tuner, workstation, zoom lens

## Scientific and laboratory instruments (20)

analyzer, autoclave, barometer, calorimeter, centrifuge, digester,
electrostatic precipitator, inclinometer, incubator, indicator,
metal detector, piezometer, reactor, reflectometer, scaler, sterilizer,
strain gauge, weather station, weathervane, windsock

## Clocks and musical instruments (9)

digital clock, electric clock, grand piano, longcase clock, pendulum clock,
recorder, sundial, upright piano, water clock

## Textiles and clothing (12)

braid, comb, flannel, jumper, linen, pigtail, sailcloth, sheath, shroud, tag,
trimming, tucker

## Wood species (relevant later to timber grades) (17)

ash, birch, cedar, douglas fir, ebony, elm, fir, hemlock, larch, maple, pine,
poplar, sycamore, teak, white pine, white poplar, yellow pine

## Geology and minerals not used as building stone here (8)

anthracite, chert, diatomaceous earth, fuller's earth, graphite, rock salt,
tufa, tuff

## Civil and industrial works outside buildings (14)

capstan, flume, hydraulic ram, incinerator, kiln, mill, millstone, penstock,
silo, tetrapod, traffic island, tun, water wheel, weir

## Industrial and miscellaneous items (76)

accumulator, bark, bead, breathing apparatus, bubbler, buffer, by-product,
cage, capsule, cascade, changer, chemical, classifier, clump, coagulant,
compressed air, contact, converter, convertor, cradle, detonator, diaphragm,
drive, dropper, dust, dye, electrode, equalizer, explosive, feeder, filament,
fin, flint glass, font, fountain, fuel cell, grab, guide, hub, inducer,
injector, lead glass, lectern, limiter, loop, manganese steel,
milling machine, modifier, natural resin, nickel steel, opal glass, pack,
package, padding, petrol, pod, pouch, press, pulpit, reflector, restraint,
ring, sawdust, segment, shaping machine, sharpener, slide, slot, smoker,
span, spile, spine, spray, sprocket, thread, waste
