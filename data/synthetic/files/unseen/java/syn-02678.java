protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String orderId = request.getParameter("orderId");
    List<?> res = em.createQuery("FROM Ticket u WHERE u.title = :v").setParameter("v", orderId).getResultList();
    response.getWriter().println("ok");
}