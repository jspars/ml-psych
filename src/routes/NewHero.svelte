<script>
	import { base } from '$app/paths';
</script>

<section id="hero" class="hero d-flex align-items-center">
	<div class="container">
		<div class="row">
			<div class="col-xl-4">
				<h1 class="outline-it">Lawson Psychotherapy</h1>
				<p class="text-2xl text-gray-200">Making meaning together</p>
				<div class="d-flex">
					<a href="{base}/contact" data-sveltekit-reload class="btn btn-warning">Get Started</a>
				</div>
			</div>
		</div>
	</div>
</section>

<style>
	.outline-it {
		color: white;
		-webkit-text-fill-color: white; /* Will override color (regardless of order) */
		-webkit-text-stroke: 1px black;
	}

	.hero {
		width: 100%;
		min-height: 75vh;
		background: url('/images/test-hero-ill.png') center;
		background-size: cover;
		background-attachment: fixed;
		position: relative;
		padding: 120px 0;
		z-index: 3;
		overflow: hidden;
	}

	@media (min-width: 650px) {
		.hero:after {
			position: absolute;
			content: '';
			width: 40%;
			background: var(--color-secondary);
			top: 0;
			bottom: 0;
		}

		h1 {
			font-size: 6rem;
		}
	}

	.hero:before {
		position: absolute;
		content: '';
		background: rgba(27, 47, 69, 0.4);
		inset: 0;
	}

	@media (max-width: 650px) {
		.hero:before {
			/* background: rgba(27, 47, 69, 0.7); */
		}

		h1 {
			font-size: 2.8rem;
		}
	}

	.hero .container {
		z-index: 1;
	}

	@media (max-width: 640px) {
		.hero h1 {
			font-size: 36px;
			line-height: 0.75;
		}

		.outline-it {
			color: white;
			-webkit-text-fill-color: white; /* Will override color (regardless of order) */
			-webkit-text-stroke: 1px white;
		}
	}
</style>
