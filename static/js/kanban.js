/* kanban.js — drag-and-drop kanban board */
(function () {
  'use strict';

  let draggedCard = null;

  function init() {
    document.querySelectorAll('.task-card').forEach(card => {
      card.addEventListener('dragstart', onDragStart);
      card.addEventListener('dragend', onDragEnd);
    });

    document.querySelectorAll('.kanban-cards').forEach(col => {
      col.addEventListener('dragover', onDragOver);
      col.addEventListener('dragleave', onDragLeave);
      col.addEventListener('drop', onDrop);
    });
  }

  function onDragStart(e) {
    draggedCard = this;
    this.classList.add('dragging');
    e.dataTransfer.effectAllowed = 'move';
    e.dataTransfer.setData('text/plain', this.dataset.taskId);
  }

  function onDragEnd() {
    this.classList.remove('dragging');
    document.querySelectorAll('.kanban-cards').forEach(c => c.classList.remove('drag-over'));
    draggedCard = null;
  }

  function onDragOver(e) {
    e.preventDefault();
    e.dataTransfer.dropEffect = 'move';
    this.classList.add('drag-over');

    const afterEl = getDragAfterElement(this, e.clientY);
    if (afterEl) {
      this.insertBefore(draggedCard, afterEl);
    } else {
      this.appendChild(draggedCard);
    }
  }

  function onDragLeave() {
    this.classList.remove('drag-over');
  }

  function onDrop(e) {
    e.preventDefault();
    this.classList.remove('drag-over');

    const taskId = e.dataTransfer.getData('text/plain');
    const colEl = this.closest('.kanban-col');
    const newStatus = colEl ? colEl.dataset.status : null;

    if (taskId && newStatus) {
      updateTaskStatus(taskId, newStatus);
    }
  }

  function getDragAfterElement(container, y) {
    const draggables = [...container.querySelectorAll('.task-card:not(.dragging)')];
    return draggables.reduce((closest, child) => {
      const box = child.getBoundingClientRect();
      const offset = y - box.top - box.height / 2;
      if (offset < 0 && offset > closest.offset) {
        return { offset, element: child };
      }
      return closest;
    }, { offset: Number.NEGATIVE_INFINITY }).element;
  }

  function updateTaskStatus(taskId, status) {
    fetch(`/tasks/${taskId}/status/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCookie('csrftoken'),
      },
      body: JSON.stringify({ status }),
    })
      .then(r => r.json())
      .then(data => {
        if (!data.success) console.warn('Status update failed');
      })
      .catch(err => console.error('Error updating task status:', err));
  }

  function getCookie(name) {
    let val = null;
    document.cookie.split(';').forEach(c => {
      const [k, v] = c.trim().split('=');
      if (k === name) val = decodeURIComponent(v);
    });
    return val;
  }

  document.addEventListener('DOMContentLoaded', init);
})();
