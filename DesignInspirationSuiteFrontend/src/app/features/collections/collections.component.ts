import { Component, inject, signal, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { InspirationService } from '../../core/services/inspiration.service';
import { Collection, CollectionDetail } from '../../core/models/inspiration.models';

@Component({
  selector: 'app-collections',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './collections.component.html',
})
export class CollectionsComponent implements OnInit {
  private svc = inject(InspirationService);

  collections = signal<Collection[]>([]);
  selected = signal<CollectionDetail | null>(null);
  loading = signal(true);
  detailLoading = signal(false);

  showNewModal = signal(false);
  newName = signal('');
  newDesc = signal('');
  creating = signal(false);

  ngOnInit() { this.loadCollections(); }

  loadCollections() {
    this.loading.set(true);
    this.svc.getCollections().subscribe({
      next: (c) => { this.collections.set(c); this.loading.set(false); },
      error: () => this.loading.set(false)
    });
  }

  selectCollection(id: number) {
    this.detailLoading.set(true);
    this.svc.getCollection(id).subscribe({
      next: (c) => { this.selected.set(c); this.detailLoading.set(false); },
      error: () => this.detailLoading.set(false)
    });
  }

  clearSelected() { this.selected.set(null); }

  createCollection() {
    const name = this.newName().trim();
    if (!name) return;
    this.creating.set(true);
    this.svc.createCollection(name, this.newDesc()).subscribe({
      next: () => {
        this.creating.set(false);
        this.showNewModal.set(false);
        this.newName.set('');
        this.newDesc.set('');
        this.loadCollections();
      },
      error: () => this.creating.set(false)
    });
  }

  deleteCollection(id: number) {
    this.svc.deleteCollection(id).subscribe(() => {
      if (this.selected()?.id === id) this.selected.set(null);
      this.loadCollections();
    });
  }

  deletePalette(id: number) {
    this.svc.deletePalette(id).subscribe(() => {
      if (this.selected()) this.selectCollection(this.selected()!.id);
    });
  }

  deleteMoodboard(id: number) {
    this.svc.deleteMoodboard(id).subscribe(() => {
      if (this.selected()) this.selectCollection(this.selected()!.id);
    });
  }
}
