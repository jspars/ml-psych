<script>
	/**
	 * About — v2. Copy carried over verbatim from the v1 page; the v1
	 * `AboutCard` (Bootstrap card with the portrait + credentials) becomes a
	 * plain aside: portrait, name, licenses, degrees. The aside comes first in
	 * the DOM so the reading order introduces the person before the biography
	 * (and keeps v1's mobile order, card above copy); at wide widths it moves
	 * to the right column.
	 */
	import { base } from '$app/paths';
	import PageHeader from '$lib/components/sections/PageHeader.svelte';
	import Card from '$lib/components/primitives/Card.svelte';

	const expertise = [
		'Individuals who wish to examine family of origin concerns',
		'Individuals who have experienced religious trauma',
		'Members of the LGBTQIA+ community',
		'Trans* folks exploring gender identity and transition',
		'Women’s issues and experiences',
		'Individuals processing and recovering from traumatic experience',
		'First generation college students and the transition to college and graduate school',
		'Neurodiverse couples'
	];

	const degrees = [
		{ degree: 'PhD', field: 'Clinical Psychology', school: 'Duquesne University' },
		{ degree: 'MA', field: 'Clinical Psychology', school: "Saint Michael's College" },
		{
			degree: 'BA',
			field: 'Psychology and Writing, Rhetoric, and Communication',
			school: 'Transylvania University'
		}
	];
</script>

<PageHeader title="About" />

<section class="section about">
	<div class="container about__grid">
		<aside class="about__aside">
			<Card header ratio={false}>
				<img
					slot="header"
					class="about__portrait"
					src="{base}/images/mlawson.webp"
					alt="Monica Lawson, PhD."
					width="1024"
					height="1536"
					loading="lazy"
				/>

				<h2 slot="title" class="about__name">Monica Lawson, PhD.</h2>

				<div slot="body" class="about__card-body">
					<p class="about__licenses">
						Licensed Clinical Psychologist, VA<br />
						Licensed Psychologist, PA
					</p>
					<ul class="about__degrees">
						{#each degrees as row (row.degree)}
							<li>
								{row.degree}
								{row.field}, <em>{row.school}</em>
							</li>
						{/each}
					</ul>
				</div>
			</Card>
		</aside>

		<div class="prose stack">
			<p>
				Born and raised in Kentucky, after spending my graduate training in the Northeast, I was
				ready to return to the warmer weather and sunshine of the South.
			</p>
			<p>
				Due to this desire, I completed my APA accredited pre-doctoral internship at Western
				Carolina University in Cullowhee, NC and completed a post-doc at Friendly City Psychology in
				Harrisonburg, VA.
			</p>
			<p>
				I opened Lawson Psychotherapy in Harrisonburg in early 2024, where I shared space with a
				team of women health care providers at Plena Integrative Health Center. Missing
				opportunities often found in a larger city, in the summer 2025, I relocated my practice to
				Richmond, Virginia where I currently provide individual and relationship therapy, online and
				in person.
			</p>

			<h2>My approach</h2>
			<p>
				I believe being deeply understood, in the context of a safe and collaborative therapeutic
				relationship, is the catalyst for healing and transformation. In our work together, what
				often are considered symptoms are viewed as important messages about one’s lived experiences
				and psychological needs. We will work together to understand your distress, and the deeper
				meaning underlying that distress. My focus in therapy is on understanding the root cause of
				your suffering, rather than focusing on treating symptoms alone.
			</p>
			<p>
				My orientation to clinical work is grounded in psychodynamic, humanistic, existential, and
				phenomenological approaches to human suffering. I see our early experiences as largely
				influential and formative of our later adult experiences. With this in mind, much of my work
				draws on attachment theory, and understanding how early relationships shape and inform how
				we relate with others in adulthood. I also take seriously how experiences of oppression
				contribute to distress and suffering. I actively integrate a focus on various aspects of
				identity (i.e. gender, sexual orientation, ability, race, class, socioeconomic status,
				spirituality) and how those aspects shape and inform your experience in the world. As a
				psychodynamic psychologist drawing upon self-psychology, I focus on how unmet psychological
				needs may contribute to your experience of suffering.
			</p>
			<p>
				I provide both individual and couples/relationship therapy. In working with couples, I
				integrate psychoanalytic/psychodynamic therapy, and Sue Johnson’s Emotionally Focused
				Therapy for Couples. Using these approaches, I help couples identify, examine, and change
				patterns they find themselves stuck in, alongside understanding the softer and more
				vulnerable emotions present in couples’ distress. We also examine family of origin
				contributors to couples’ distress, and unconscious dynamics at play in patterns of
				interaction.
			</p>

			<p>My areas of expertise include working with:</p>
			<ul>
				{#each expertise as item (item)}
					<li>{item}</li>
				{/each}
			</ul>

			<h2>Advanced Training</h2>
			<p>
				I continue to grow and hone my therapeutic approach by participating in advanced training.
				My PhD program focused on psychodynamic, phenomenological, and critical psychological
				approaches to understanding human development and suffering. This means, I take what happens
				in your early development very seriously, alongside exploring the ways societal structures
				and systems contribute to your experiences in the world.
			</p>
			<p>
				I’ve completed an advanced certificate in <strong
					>Integrative Psychoanalytic Couple Therapy</strong
				>
				through the Institute for Clinical Social Work, a psychodynamic graduate institute in Chicago,
				under the direction of Dr. Carla Leone, Dr. Arthur Nielsen, and Dr. Karen Bloomberg. I also continue
				to study with the Training and Research in Intersubjective Self Psychology (TRISP) Foundation
				in New York, NY and am a member of The International Association for Psychoanalytic Self-Psychology
				(IAPSP).
			</p>
			<p>
				Currently, I am completing ongoing training in Autistic Centered Therapy and in
				Neuro-affirming therapy.
			</p>
			<p>
				I am always seeking continuing education as a life-long learner, and as someone who is
				passionate about providing meaningful and effective psychotherapy.
			</p>
		</div>
	</div>
</section>

<style>
	.about {
		padding-block-start: 0;
	}

	.about__grid {
		display: grid;
		gap: var(--space-l);
		align-items: start;
	}

	/* The portrait is the card's media header: `ratio={false}` lets the image's
	   own 2:3 ratio drive the height (Card's cover rules still apply). */
	.about__portrait {
		display: block;
	}

	/* Card supplies the name's type (body face, --step-1 semibold) via its
	   `[slot='title']` rule — no page override needed. */

	/* Interior pages run h1 at --step-3 (PageHeader), one step under the
	   landing h1; section h2s drop to --step-2 so the outline stays visible.
	   Scoped to the prose column — the card's own title keeps Card's sizing. */
	.about .prose h2 {
		font-size: var(--step-2);
	}

	/* Card zeroes margins on every direct child of the slotted body wrapper,
	   so the gap above the list is padding (unaffected by that rule). */
	.about__card-body p {
		margin: 0;
	}

	.about__degrees {
		padding-block-start: var(--space-2xs);
		padding-inline-start: var(--space-s);
		list-style: disc;
	}

	.about__degrees li + li {
		margin-block-start: var(--space-3xs);
	}

	@media (min-width: 64rem) {
		.about__grid {
			grid-template-columns: minmax(0, 1fr) minmax(0, 22.5rem);
			gap: var(--space-xl);
		}

		.about__aside {
			order: 2;
		}
	}
</style>
