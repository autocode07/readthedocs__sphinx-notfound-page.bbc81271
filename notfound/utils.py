import docutils
import re

from sphinx.builders.dirhtml import DirectoryHTMLBuilder


def replace_uris(app, doctree, nodetype, nodeattr):
    """
    Replace ``nodetype`` URIs from ``doctree`` to the proper one.

    If ``nodetype`` is an image (``docutils.nodes.image``), the URL is prefixed
    with ``Builder.imagedir`` and the original image path is added to
    ``Builder.images`` so it's copied using Sphinx's internals before
    finalizing the building.

    :param app: Sphinx Application
    :type app: sphinx.application.Sphinx

    :param doctree: doctree representing the document
    :type doctree: docutils.nodes.document

    :param nodetype: type of node to replace URIs
    :type nodetype: docutils.nodes.Node

    :param nodeattr: node attribute to be replaced
    :type nodeattr: str
    """
    builder = app.builder
    
    # Traverse the doctree to find all nodes of the specified type
    for node in doctree.traverse(nodetype):
        # Check if the node has the specified attribute
        if nodeattr in node:
            original_uri = node[nodeattr]
            
            # Special handling for image nodes
            if nodetype == docutils.nodes.image:
                # Add the original image path to builder.images for copying
                builder.images[original_uri] = original_uri
                
                # Prefix the URI with the image directory
                if builder.imagedir:
                    node[nodeattr] = builder.imagedir + '/' + original_uri
                else:
                    node[nodeattr] = original_uri
            else:
                # For non-image nodes, keep the original URI
                # (this could be extended for other node types if needed)
                node[nodeattr] = original_uri
