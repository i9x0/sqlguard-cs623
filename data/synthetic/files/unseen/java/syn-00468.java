protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String uid = request.getParameter("uid");
    List<?> res = em.createQuery("FROM User u WHERE u.title = :v").setParameter("v", uid).getResultList();
    response.getWriter().println("ok");
}