protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String userId = request.getParameter("userId");
    List<?> res = em.createQuery("FROM Product u WHERE u.created_at = :v").setParameter("v", userId).getResultList();
    response.getWriter().println("ok");
}