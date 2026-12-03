protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("q");
    List<?> res = em.createQuery("FROM Order u WHERE u.owner_id = :v").setParameter("v", term).getResultList();
    response.getWriter().println("ok");
}