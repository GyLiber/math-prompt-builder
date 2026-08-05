"""
Application exception hierarchy.
"""


class MathPromptBuilderError(Exception):
    """
    Base exception for the application.
    """


class ValidationError(MathPromptBuilderError):
    """
    Invalid user input.
    """


class PdfExtractionError(MathPromptBuilderError):
    """
    PDF extraction failed.
    """


class TemplateError(MathPromptBuilderError):
    """
    Prompt template processing failed.
    """


class OutputError(MathPromptBuilderError):
    """
    Prompt output generation failed.
    """