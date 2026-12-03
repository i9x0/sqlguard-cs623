protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String input = request.getParameter("item");
    List<?> res = em.createQuery("FROM Invoice u WHERE u.created_at = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}