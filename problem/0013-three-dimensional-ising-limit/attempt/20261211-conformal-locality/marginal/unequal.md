# 两团取不同宽度时的必要质量

沿用[右团估计 (1)–(5)](cluster.md)、[极点分段 (3)–(4)](probe.md)与[远横剖面增益 (1)](../shellflux/gain.md)。在非零系数的加强式以外，只用普通极点和严格降频，不用磁主方向的反演。仍对每枚实际切线单独使用。

## 结论

设线段内部缺陷不恒为零，取任意 $L,U$ 与[右团稿](cluster.md#两团的读数)的盒。记 $V_L=V-V_R$，并记 $\nu$ 为在 $Y\in K_Y$ 上对 $Z$ 的位置谱正测度积分，限在 $(W,B,Y,T_0)\in K$ 上。$\nu$ 有限，因 $K$ 在 $\Lambda\in L$。给定
$$
   0<\gamma<(3-4\beta)/5,\qquad 0<h<1/2,\qquad
    l=h^{1+\gamma},\quad r=h|\log h|,\quad
    \mathcal A_h=(m(h)m(l))^{-2}.
$$
则某个固定 $C_0$ 与所有充分小 $h$ 满足
$$
 \boxed{\qquad
       E_h=\{V_L\le C_0 l^2,\ V_R\le C_0 r^2\},
                    \qquad \nu(E_h)\ge c\,\mathcal A_h .
 \qquad}                                                            \tag{1}
$$
若另有某个固定阶 $k$ 满足 $\liminf_{q\to\infty}|1-a_{k,X}(q)|>0$，则有
$$
 \boxed{\qquad
              \int_{E_h}G_{1/h}\,d\nu\ge c\,\mathcal A_h .
 \qquad}                                                            \tag{2}
$$
$G_q=p[\theta(1-\cos(q(x-v)))]$ 如右团稿。第二式只读右团不止一个位置的部分，左团允许任意精确单点。由横反射也可交换两团，在相应方向重新选盒。

## 先在输出舍去小向量

记 $q=1/h$，
$$
     \xi=j J[(1+h^2 N^2)^{-k-1}],\qquad
     \mathcal T=\int x^2\min(1,|x|)\,\mu(dx),
$$
其中 $x$ 是相对输出质心的位置。则
$$
         \|\xi\|\le C m(h),\qquad
         \|\mathcal T^{1/2}\xi\|\le C h^{1+2\eta}
                   \quad\left(\gamma<2\eta<(3-4\beta)/5\right).
                                                                    \tag{3}
$$
第一式由[磁质量累积 (1)](../light/scalar.md#磁质量)及滑动幂。第二式用
$$
   (1+h^2N^2)^{-k-1}
                 =\frac1{k!}\int_0^\infty t^k e^{-t}e^{-t h^2N^2}\,dt .
$$
在 $th^2\le1$ 用[远端增益 (1)](../shellflux/gain.md#结论)，其余用 $\mathcal T\le\Lambda^2$ 及[高斯图界 (3)](../light/scalar.md#Gaussian-的图上盖)。可先在两个紧热时之间积分再由图闭性恢复。故投掉 $\mathcal T>l^2$ 的部分只损失 $O(h^{2\eta-\gamma})$ 的普通范数。又由[极点余弦原像 (4)](probe.md#极点的余弦原像)，对固定足够大 $A$，
$$
                      \|\mathbf1_{\Lambda'>Ar}\xi\|=o(1).
$$
将两份条件都保留的普通向量记为 $\widetilde\xi$。没有对投影后的向量索取图上盖。

取 $B'=1$，则 $\langle B'\widetilde\xi,T\psi\rangle$ 趋于非零常数。理由与[极点的固定配对 (3)](probe.md#从磁主方向到固定配对)相同，直接将未调制的极点换回裸磁腿即可。若证 (2)，先取 $B'=1-\mu(\cos qx)$，由该页 (3) 及系数假设，配对绝对值有严格正下界。再换成 $B'=G_q'$，按[右团误差 (3)](cluster.md#一次移槽)改变量至多 $C q r^2m(h)=o(1)$。各步都只与原固定普通向量 $T\psi$ 配对。

## 分开两个方差窗

将右团稿的 $P_h$ 换成
$$
       P=\chi\,\zeta(V_L/l^2)\zeta(V_R/r^2),
$$
其中 $\zeta$ 为实光滑截断，在充分大的固定紧段恒一，支在 $[-C_0,C_0]$ 内。若在插入点 $y\in I$ 处两端守恒读数相同，则输入读数等于
$$
                 p=(1-w)\delta_y+w p',\qquad w=b'/b
$$
的相应读数。此处增加一枚守恒荷 $H_{x^2\theta}$，与前面四枚一起确定两团各自的方差。由 $Y'\in J$ 及 $\theta=1$ 在 $J$ 的固定邻域，
$$
 \begin{aligned}
   V_L&\le w p'((1-\theta)(x-y)^2)
           \le C\int x^2\min(1,|x|)\,\mu(dx)\le C l^2,\\
   V_R&\le w p'(\theta(x-Y')^2)\le (\Lambda')^2\le A^2 r^2 .
 \end{aligned}
$$
左边第一行用 $y$ 作候选中心，绝对横位置 $x$ 有 $1-\theta(x)\ne0$ 时，$|x-Y'|$ 与零分离。两式允许选固定 $\zeta$ 使 $P$ 在这些值及邻域恒一。因此可用[普通输出上的移槽 (4)](cluster.md#一次移槽)，得
$$
   \langle\widetilde\xi,T\psi\rangle
                      =\langle\widetilde\xi,TP\psi\rangle,\qquad
   \langle G_q'\widetilde\xi,T\psi\rangle
             =\langle (b')^{-1}\widetilde\xi,T bG_qP\psi\rangle .
                                                                    \tag{4}
$$

在 $K$ 上 $\mathcal G(V_L)\le C V_L$ 且 $\mathcal G(V_R)\le C V_R$。例如右团读数的一阶变分为
$$
                   d_{V_R}(x)=2\theta(x)(x-v)+\theta'(x)(x-v)^2 .
$$
$\theta'$ 有固定紧支撑且 $|\theta'|^2\le C\theta(1-\theta)$，故得上盖，左团同理。于是 $\mathcal G(P)\le C l^{-2}\mathbf1_{E_h\cap K}$，这里 $K$ 代表相应的谱事件。另有
$$
               0\le G_q\le2,\qquad
                         \mathcal G(G_q)\le C q^2 G_q .
$$
在[右团梯度 (5)](cluster.md#输入图)的 $d_G$ 中用 $(1-\cos t)^2,\sin^2 t\le 2(1-\cos t)$，以及 $p(d_v^2)\le C$ 即可。故 $|G_q P|^2+l^2\mathcal G(G_qP)\le C G_q\mathbf1_{E_h\cap K}$，利用了 $l q\le1$。

按右团稿的调和输入图估计及[临界图界 (5)](compact.md#按真实磁幂计的临界域)，在 (4) 中分别有
$$
        \|T P\psi\|\le C m(l)\sqrt{\nu(E_h)},\qquad
        \|T bG_qP\psi\|\le C m(l)\left(\int_{E_h} G_q\,d\nu\right)^{1/2}.
$$
与 (3) 的普通范数和相应的非零下界合并，即证 (1)–(2)。不能只把 $V_L+V_R$ 换成较小的 $l^2$，因为远端增益只控制属于另一团的尾部。
