# Loyalty Points Reconcile

Nightly reconciliation of loyalty programme points transactions. The job compares
points earned and redeemed at the outlets with the member ledger and writes a
mismatch report for the loyalty operations team.

It runs every night at 03:00 from a systemd timer on the batch host, against the
points database on `loyalty-db.sandschina.com`. The connection settings come from
`.env` in the service folder, which the unit loads with `EnvironmentFile=`.

To deploy, copy the folder to `/opt/loyalty-points-reconcile`, install the
packages in `requirements.txt`, and enable `loyalty-reconcile.timer`.
