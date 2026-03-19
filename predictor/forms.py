from django import forms


FEATURE_NAMES = [
    ('mean_radius', 'Mean Radius'),
    ('mean_texture', 'Mean Texture'),
    ('mean_perimeter', 'Mean Perimeter'),
    ('mean_area', 'Mean Area'),
    ('mean_smoothness', 'Mean Smoothness'),
    ('mean_compactness', 'Mean Compactness'),
    ('mean_concavity', 'Mean Concavity'),
    ('mean_concave_points', 'Mean Concave Points'),
    ('mean_symmetry', 'Mean Symmetry'),
    ('mean_fractal_dimension', 'Mean Fractal Dimension'),
    ('radius_error', 'Radius Error'),
    ('texture_error', 'Texture Error'),
    ('perimeter_error', 'Perimeter Error'),
    ('area_error', 'Area Error'),
    ('smoothness_error', 'Smoothness Error'),
    ('compactness_error', 'Compactness Error'),
    ('concavity_error', 'Concavity Error'),
    ('concave_points_error', 'Concave Points Error'),
    ('symmetry_error', 'Symmetry Error'),
    ('fractal_dimension_error', 'Fractal Dimension Error'),
    ('worst_radius', 'Worst Radius'),
    ('worst_texture', 'Worst Texture'),
    ('worst_perimeter', 'Worst Perimeter'),
    ('worst_area', 'Worst Area'),
    ('worst_smoothness', 'Worst Smoothness'),
    ('worst_compactness', 'Worst Compactness'),
    ('worst_concavity', 'Worst Concavity'),
    ('worst_concave_points', 'Worst Concave Points'),
    ('worst_symmetry', 'Worst Symmetry'),
    ('worst_fractal_dimension', 'Worst Fractal Dimension'),
]


class CancerPredictionForm(forms.Form):
    """Form with all 30 breast cancer features as float inputs."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, label in FEATURE_NAMES:
            self.fields[field_name] = forms.FloatField(
                label=label,
                required=True,
                widget=forms.NumberInput(attrs={
                    'class': 'form-input',
                    'placeholder': f'Enter {label}',
                    'step': 'any',
                    'id': f'id_{field_name}',
                }),
            )
