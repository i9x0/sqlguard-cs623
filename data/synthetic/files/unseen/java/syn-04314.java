protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("status");
    List<?> res = em.createQuery("FROM User u WHERE u.category = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}