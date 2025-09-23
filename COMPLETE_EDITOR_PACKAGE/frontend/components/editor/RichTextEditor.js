import React, { useRef, useEffect, forwardRef, useImperativeHandle } from 'react';

const RichTextEditor = forwardRef(({ 
  value = '', 
  onChange, 
  placeholder = 'Start writing your article...', 
  onImageUpload,
  className = ''
}, ref) => {
  const editorRef = useRef(null);
  const tinymceRef = useRef(null);

  useImperativeHandle(ref, () => ({
    getContent: () => {
      return tinymceRef.current ? tinymceRef.current.getContent() : '';
    },
    setContent: (content) => {
      if (tinymceRef.current) {
        tinymceRef.current.setContent(content);
      }
    },
    focus: () => {
      if (tinymceRef.current) {
        tinymceRef.current.focus();
      }
    }
  }));

  useEffect(() => {
    // Load TinyMCE script if not already loaded
    if (!window.tinymce) {
      const script = document.createElement('script');
      script.src = 'https://cdn.tiny.cloud/1/no-api-key/tinymce/6/tinymce.min.js';
      script.onload = initTinyMCE;
      document.head.appendChild(script);
    } else {
      initTinyMCE();
    }

    return () => {
      if (tinymceRef.current) {
        tinymceRef.current.remove();
      }
    };
  }, []);

  const initTinyMCE = () => {
    if (!window.tinymce || !editorRef.current) return;

    window.tinymce.init({
      target: editorRef.current,
      height: 600,
      menubar: false,
      branding: false,
      plugins: [
        'advlist', 'autolink', 'lists', 'link', 'image', 'charmap', 'preview',
        'anchor', 'searchreplace', 'visualblocks', 'code', 'fullscreen',
        'insertdatetime', 'media', 'table', 'help', 'wordcount', 'emoticons'
      ],
      toolbar: 'undo redo | blocks | bold italic underline strikethrough | ' +
        'alignleft aligncenter alignright alignjustify | ' +
        'bullist numlist outdent indent | removeformat | ' +
        'link image media table | code preview fullscreen | help',
      content_style: `
        body { 
          font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
          font-size: 16px; 
          line-height: 1.6; 
          color: #333;
          max-width: 800px;
          margin: 0 auto;
          padding: 20px;
        }
        h1, h2, h3, h4, h5, h6 { 
          font-family: 'Georgia', serif;
          margin-top: 1.5em;
          margin-bottom: 0.5em;
          line-height: 1.2;
        }
        h1 { font-size: 2.5em; }
        h2 { font-size: 2em; }
        h3 { font-size: 1.5em; }
        p { margin-bottom: 1em; }
        blockquote {
          border-left: 4px solid #ddd;
          margin: 1.5em 0;
          padding: 0.5em 1em;
          font-style: italic;
          background: #f9f9f9;
        }
        img {
          max-width: 100%;
          height: auto;
          border-radius: 8px;
          box-shadow: 0 4px 12px rgba(0,0,0,0.1);
          margin: 1em 0;
        }
        code {
          background: #f4f4f4;
          padding: 2px 4px;
          border-radius: 3px;
          font-family: 'Courier New', monospace;
        }
        pre {
          background: #f4f4f4;
          padding: 1em;
          border-radius: 5px;
          overflow-x: auto;
        }
        .mce-content-body[data-mce-placeholder]:not(.mce-visualblocks)::before {
          color: #888;
          font-style: italic;
        }
      `,
      placeholder: placeholder,
      setup: (editor) => {
        tinymceRef.current = editor;
        
        editor.on('change', () => {
          const content = editor.getContent();
          onChange && onChange(content);
        });

        editor.on('input', () => {
          const content = editor.getContent();
          onChange && onChange(content);
        });

        // Custom image upload handler
        if (onImageUpload) {
          editor.on('paste', (e) => {
            const items = (e.clipboardData || e.originalEvent.clipboardData).items;
            for (let item of items) {
              if (item.type.indexOf('image') !== -1) {
                e.preventDefault();
                const file = item.getAsFile();
                handleImageUpload(file, editor);
                break;
              }
            }
          });

          // Add custom image upload button
          editor.ui.registry.addButton('custom_image', {
            icon: 'image',
            tooltip: 'Upload Image',
            onAction: () => {
              const input = document.createElement('input');
              input.type = 'file';
              input.accept = 'image/*';
              input.onchange = (e) => {
                const file = e.target.files[0];
                if (file) {
                  handleImageUpload(file, editor);
                }
              };
              input.click();
            }
          });
        }
      },
      init_instance_callback: (editor) => {
        if (value) {
          editor.setContent(value);
        }
      }
    });
  };

  const handleImageUpload = async (file, editor) => {
    if (!onImageUpload || !file) return;

    try {
      // Show loading placeholder
      const loadingId = 'loading_' + Date.now();
      editor.insertContent(`<img id="${loadingId}" src="data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAwIiBoZWlnaHQ9IjEwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cmVjdCB3aWR0aD0iMjAwIiBoZWlnaHQ9IjEwMCIgZmlsbD0iI2YwZjBmMCIvPjx0ZXh0IHg9IjUwJSIgeT0iNTAlIiBkb21pbmFudC1iYXNlbGluZT0ibWlkZGxlIiB0ZXh0LWFuY2hvcj0ibWlkZGxlIiBmb250LXNpemU9IjE0IiBmaWxsPSIjOTk5Ij5VcGxvYWRpbmcuLi48L3RleHQ+PC9zdmc+" alt="Uploading..." style="max-width: 200px;" />`);

      // Upload image
      const imageUrl = await onImageUpload(file);
      
      // Replace loading placeholder with actual image
      const loadingImg = editor.dom.get(loadingId);
      if (loadingImg && imageUrl) {
        editor.dom.setAttribs(loadingImg, {
          src: imageUrl,
          id: null,
          alt: file.name || 'Uploaded image',
          style: 'max-width: 100%; height: auto; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); margin: 1em 0;'
        });
      }
    } catch (error) {
      console.error('Error uploading image:', error);
      // Remove loading placeholder on error
      const loadingImg = editor.dom.get(loadingId);
      if (loadingImg) {
        editor.dom.remove(loadingImg);
      }
      alert('Failed to upload image. Please try again.');
    }
  };

  return (
    <div className={`rich-text-editor ${className}`}>
      <textarea
        ref={editorRef}
        style={{ width: '100%', height: '600px' }}
        defaultValue={value}
      />
    </div>
  );
});

RichTextEditor.displayName = 'RichTextEditor';

export default RichTextEditor;