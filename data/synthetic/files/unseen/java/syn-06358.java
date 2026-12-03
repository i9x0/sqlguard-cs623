public ResultSet getInvoice(Connection conn, String uid) throws SQLException {
    List<?> res = em.createQuery("FROM Payment u WHERE u.username = :v").setParameter("v", uid).getResultList();
    return null;
}