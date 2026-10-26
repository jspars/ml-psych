<script>
	/**
	 * FAQ — native `<details>` disclosure list (no JavaScript, works without
	 * hydration, and prints open). Each `summary` carries its own h2 so the
	 * document outline still reads as a list of questions.
	 *
	 * Copy is owner-editable and marked up here rather than in `data/` because
	 * the answers carry inline emphasis and route links that must stay
	 * type-safe (`base`-aware hrefs).
	 *
	 * Motion: the panel expands/collapses with a height transition where the
	 * browser supports `::details-content` + `interpolate-size` (Chrome 131+);
	 * elsewhere it opens instantly. The global reduced-motion reset zeroes the
	 * transition, so no explicit gate is needed.
	 */
	import { base } from '$app/paths';
</script>

<section class="faq">
	<div class="container">
		<details class="faq__item">
			<summary><h2>How do we get started?</h2></summary>
			<div class="faq__answer">
				<p>
					<strong
						>Complete the <a href="{base}/contact" data-sveltekit-reload>contact form</a>.</strong
					>
					Once received, I will reach out to schedule an initial consultation.
				</p>
				<p>
					The initial consultation is a 30 to 45 minute, virtual, no cost, consultation to get know
					you, what is bringing you to therapy, and to assess whether we are a good fit to work
					together. I will ask you some questions, tell you more about my therapeutic approach, and
					you will have time to ask me questions as well.
				</p>
				<p>
					The working relationship between therapist and client is vital to the success of therapy,
					and therapy is a significant investment of time and resources, so finding a therapist with
					whom you feel a good rapport is important.
				</p>
			</div>
		</details>

		<details class="faq__item">
			<summary><h2>Do you accept insurance?</h2></summary>
			<div class="faq__answer">
				<p>
					I currently work with a third party platform to bill insurance <strong
						>for individual therapy <em>only</em></strong
					>. If we agree to work together, and you wish to use insurance, we will discuss this
					platform and billing during our initial consultation.
					<strong
						>I currently can accept commercial Anthem/BCBS and Aetna plans for people located in
						Virginia only.</strong
					>
				</p>
			</div>
		</details>

		<details class="faq__item">
			<summary><h2>Can I use insurance for couples or relationship therapy?</h2></summary>
			<div class="faq__answer">
				<p>
					Unfortunately, <strong>probably not</strong>. Many health insurance policies do not cover
					relationship, couples, or marital therapy, as couples therapy is not specifically focused
					on treating a mental health disorder. Couples therapy is focused on helping individuals
					improve their romantic relationships. This is not considered a medically necessary service
					by most health insurance policies.
				</p>
			</div>
		</details>

		<details class="faq__item">
			<summary><h2>What is an intake?</h2></summary>
			<div class="faq__answer">
				<p>
					An intake is <strong>a first session, where I will gather background information</strong>
					related to your reasons for seeking therapy, your developmental history, and other information
					that helps me better understand you and what is bringing you to therapy. Ideally, I prefer 90
					minutes for the intake, to allow enough time to gather this information.
				</p>
			</div>
		</details>

		<details class="faq__item">
			<summary><h2>How long do sessions last?</h2></summary>
			<div class="faq__answer">
				<p>
					<strong>Individual sessions typically last between 50 and 55 minutes</strong> and are held weekly.
					We may meet more or less frequently if appropriate. We will discuss frequency of sessions in
					our first meeting.
				</p>
				<p>
					Couples sessions vary in length due to various factors. When possible, <strong
						>I prefer to see couples for at least 75 minutes, once a week</strong
					>. If schedules do not allow for a 75 minute session, we will meet for 50-55 minutes.
				</p>
			</div>
		</details>

		<details class="faq__item">
			<summary
				><h2>What if I am not located in Virginia, and I’d like to work with you?</h2></summary
			>
			<div class="faq__answer">
				<p>
					If you are located in a PSYPACT&reg; state <strong>we can potentially</strong> work together.
					PSYPACT&reg; allows authorized psychologists to work across state lines.
				</p>
				<p>
					See my <a href="{base}/psypact">PSYPACT&reg; page here</a> for more information and for a link
					to the PSYPACT&reg; official map to see if you live in a PSYPACT&reg; state.
				</p>
				<p>
					As a reminder, <strong
						>I am unable to bill insurance for clients who are not located in Virginia</strong
					>.
				</p>
			</div>
		</details>
	</div>
</section>

<style>
	.faq {
		padding-block: 0 var(--space-xl);
	}

	.faq__item {
		border-block-end: 1px solid var(--border);
	}

	.faq__item summary {
		display: flex;
		align-items: baseline;
		justify-content: space-between;
		gap: var(--space-s);
		padding-block: var(--space-s);
		cursor: pointer;
		list-style: none;
	}

	.faq__item summary::-webkit-details-marker {
		display: none;
	}

	.faq__item summary h2 {
		font-size: var(--step-1);
		font-family: var(--font-body);
		font-weight: var(--weight-medium);
		line-height: var(--leading-snug);
		color: var(--text);
		transition: color var(--dur-fast) var(--ease-out);
	}

	.faq__item summary:hover h2 {
		color: var(--link);
	}

	/* Plus that becomes a close glyph — two bars drawn in currentColor so the
	   stroke weight matches at any size; a 45° rotation turns it into an ×. */
	.faq__item summary::after {
		content: '';
		flex: none;
		align-self: center;
		width: 0.875rem;
		height: 0.875rem;
		color: var(--text-muted);
		background:
			linear-gradient(currentColor, currentColor) center / 100% 1.5px no-repeat,
			linear-gradient(currentColor, currentColor) center / 1.5px 100% no-repeat;
		transition:
			transform var(--dur-fast) var(--ease-out),
			color var(--dur-fast) var(--ease-out);
	}

	.faq__item[open] summary::after {
		transform: rotate(45deg);
		color: var(--text);
	}

	.faq__answer {
		max-width: var(--measure);
		padding-block-end: var(--space-m);
	}

	.faq__answer p + p {
		margin-block-start: var(--space-s);
	}

	/* Progressive enhancement: animated open/close where supported. */
	@supports (interpolate-size: allow-keywords) {
		.faq {
			interpolate-size: allow-keywords;
		}

		.faq__item::details-content {
			block-size: 0;
			overflow: hidden;
			transition:
				block-size var(--dur-base) var(--ease-out),
				content-visibility var(--dur-base) allow-discrete;
		}

		.faq__item[open]::details-content {
			block-size: auto;
		}
	}
</style>
