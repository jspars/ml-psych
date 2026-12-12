<script>
	export let backgroundImage;
	export let headerText = 'Section Header';
	export let subheaderText = '';
</script>

<header
	id="page-header"
	class="page-header d-flex align-items-center"
	style="background: url('{backgroundImage}') top;"
>
	<div class="container">
		<div class="row">
			<div class="">
				<h1 class="text-6xl text-slate-300">{headerText}</h1>
				<h2 class="text-xl text-slate-300">{subheaderText}</h2>
			</div>
		</div>
	</div>
</header>

<style>
	.page-header {
		width: 100%;
		height: 30vh;
		position: relative;
		padding: 120px 0;
		z-index: 3;
	}

	@media (min-width: 1034px) {
		.page-header:after {
			position: absolute;
			content: '';
			width: 40%;
			background: var(--color-secondary);
			top: 0;
			bottom: 0;
		}
	}

	.page-header:before {
		position: absolute;
		content: '';
		background: rgba(27, 47, 69, 0.6);
		inset: 0;
	}

	@media (max-width: 1034px) {
		.page-header:before {
			background: rgba(27, 47, 69, 0.7);
		}
	}

	.page-header .container {
		z-index: 1;
	}

	@media (min-width: 1024px) {
		.page-header {
			background-attachment: fixed;
		}
	}

	.page-header h2 {
		margin: 0;
		font-size: 24px;
		font-weight: 300;
		line-height: 1.2;
		color: #fff;
		font-family: var(--font-secondary);
	}

	@media (max-width: 640px) {
		.page-header h2 {
			font-size: 36px;
			line-height: 1;
		}
	}
</style>
