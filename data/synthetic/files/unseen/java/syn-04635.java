public ResultSet findItems(Connection conn, String keyword) throws SQLException {
    List<?> res = em.createQuery("FROM Session u WHERE u.status = :v").setParameter("v", keyword).getResultList();
    return null;
}