import React from 'react';
import clsx from 'clsx';
import styles from './styles.module.css';

export function Card({ children, title, icon, className }) {
  return (
    <div className={clsx(styles.card, className)}>
      {icon && (
        <div className={styles.icon}>
          <span>{icon}</span>
        </div>
      )}
      {title && <h3>{title}</h3>}
      <div className={styles.content}>{children}</div>
    </div>
  );
}

export function CardGrid({ children }) {
  return <div className={styles.grid}>{children}</div>;
}
