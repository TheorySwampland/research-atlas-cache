# 中间高度的角能量与逐形状耗散

Lacia，ising-c4-07。本页取[中心输运稿](transport.md)的候选前提，特别是伸缩不变正 Radon 测度下的归一化单迹列 $m(z)$、[中心型关系 (5)](../orbit/center.md#中心在角空间上的作用)及 [08 径向联络 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)。全篇不假设整锥标准，不假设零长度分量消失。下页[条件模谱](order.md)将用本页给任意中间尺度的损失分布作比较。

## 记号和结论

角空间 $\mathcal N$ 上的共同测量由中心 $\beta(f)$ 和无量纲位置概率 $\nu(g)$ 给出。记
$$
 \mathfrak S=\mathcal K\times
    \left\{p\in\operatorname{Prob}(\mathbb R):
                         p(y)=0,\ p(y^2)\le1\right\}.
$$
前者是实际切线紧集，后者取弱拓扑，因二阶矩上盖而紧，均值连续。实际测量满足二阶矩恒一，取闭空间时允许丢掉二阶矩。写 $\mathcal B_t(G)$ 为 $\mathfrak S$ 上的连续函数 $G$ 代入
$$
          f(X)\mapsto\beta(f\circ\sigma_{-\log t}),\qquad
                      p(g)\mapsto\nu(g)
$$
的结果，$t>0$。中心和形状强交换由物理中心逐纤维保持全部光面剖面，转至正长度后在共同可数表上给出。实光滑测试代数 $\mathcal G$ 由沿流光滑的实中心函数及 $p(g)$ 生成，$g$ 实光滑紧支。它含常数且一致稠密于实连续函数。

令 $N\to\infty,\ h=h_N\to\infty,\ h/N\to0$，先取 $G\in\mathcal G$，$x>0$。对任意 $z$ 在开上半平面，记
$$
 \begin{aligned}
     v_N(x,z)&=m(Nx+hx z),\qquad G_N(x)=\mathcal B_{Nx}(G),\\
     U_N(x,z)&=\|G_N(x)v_N(x,z)\|^2,\qquad
     V_N(x,z)=\frac{h}{N^2x}\|\sqrt A\,G_N(x)v_N(x,z)\|^2 .
 \end{aligned}
$$
$A$ 是角能量，$C$ 是联络型。任一正紧区间 $I$ 上有
$$
 \boxed{\begin{aligned}
       \int_I V_N(x,z)\,dx&\le C_{I,G,z},\\
         x\partial_x U_N(x,z)&=-(\Im z)V_N(x,z)+o(1)
                                      \quad\text{于分布中}.
 \end{aligned}}                                                     \tag{1}
$$
常数及极限对 $z$ 的内紧片一致。$U_N(\cdot,z)$ 在 $L^1(I)$ 相对紧，其任何极限有非增代表。特别，耗散的正号保留在**每一份随频率搬回的中心与形状的联合测量**。各时刻所说的形状都是按真长度归一的概率。

## 乘子图

内积右线性。对 $R=\mathcal B_t(G)$，记 $\dot R$ 为只在中心变量取沿流导数再代入的结果，故 $t\partial_tR=-\dot R$。按两份输入有
$$
          [C,R]=-i\dot R,\qquad
         \Gamma_R=\tfrac12[R,[A,R]]
                \text{ 是范数一致有界的共同乘子}.                    \tag{2}
$$
$R$ 在 $\mathcal V_A=\operatorname{Dom}\sqrt A$ 上有界。说明混合项。对 $R$ 为中心生成元，$[A,R]=-i(C\dot R+\dot R C)$，形状与右端各项对易。故中心与形状间的双对易子为零。中心间的 $\Gamma$ 是两导数的乘积，形状间由 08 (3) 给出。各槽用乘积法则即得 (2)。一致图界也可用[输运稿 (8)](transport.md#去掉中心光滑度)的互补平方证明。具体有
$$
 \begin{aligned}
       \Re A(R^2a,a)&=\|\sqrt A\,Ra\|^2-\langle a,\Gamma_R a\rangle,\\
       |\Im A(R^2a,a)|&\le C_G\|a\|\,\|\sqrt A\,a\| .
 \end{aligned}                                                       \tag{3}
$$
第二式从 $A[e^{ilR^2}a]\ge0$ 对所有实 $l$ 的二次式得到。指数可在图范数取级数，双对易子后高阶项消失。这里及后文均不要求 $C$ 在底空间以算子给出。

## 高度一条带的通量

记 $c=9/4$。由[迹列递推 (1)](../orbit/center.md#命题)，对 $a=m(t+iy)$、$y>0$、$w=t+i(y+1)$ 有
$$
             (A/w+2C+w)a=(w+c/w)m(t+i(y+2))                         \tag{4}
$$
于 $\mathcal V_A^*$。令 $F=R^2$。固定 $F,y$ 作全纯函数
$$
   H_F(\zeta;y)=
   \left(\zeta+iy+\frac c{\zeta+iy}\right)
       \langle m(\bar\zeta+i(y+1)),F\, m(\zeta+i(y+1))\rangle
$$
于实轴到 $\Im\zeta=1$ 的邻域。写 $U_F(t,y)=\langle a,Fa\rangle$，
$J_F(t,y)=\int_0^1\Re H_F(t+is;y)\,ds$。由 Cauchy–Riemann 公式
$$
                   \partial_t J_F=\Im H_F(t+i;y)-\Im H_F(t;y).
$$
上边代 (4)，由 (2) 有 $2\Im C(Fa,a)=\langle a,\dot F a\rangle$。故
$$
 \begin{split}
 \partial_t J_F
   &=(y+1)U_F(t,y)
          -\left(y-\frac{cy}{t^2+y^2}\right)U_F(t,y+1)
             + U_{\dot F}(t,y)\\
   &\quad-\frac{y+1}{|w|^2}\|\sqrt A\,Ra\|^2+E_F(t,y),\\
 |E_F(t,y)|&\le C_G\left(\frac{y+1}{|w|^2}
                     +\frac{|t|}{|w|^2}\|\sqrt A\,a\|\right).
 \end{split}                                                        \tag{5}
$$
首式只对固定 $F,y$ 取偏导数。末行是 (3) 的误差，若 $G=1$ 则 $E_F=0$。这一步先除以 $w$，使右边的联络只剩已知的中心微分。

## 沿射线的精确代价

在 $t\ge 2y,\ y\ge2$，对固定 $F$ 有
$$
 \begin{aligned}
   J_F(t,y)/t&=U_F(t,y)+O_G(1/y+y/t),\\
   y\partial_y J_F(t,y)/t&=y\partial_y U_F(t,y)+O_G(1/y+y/t),\\
     y(U_F(t,y+1)-U_F(t,y))&=y\partial_y U_F(t,y)+O_G(1/y).
 \end{aligned}                                                       \tag{6}
$$
由解析收缩，任意固定 $j$ 阶导数在高度至少 $y$ 有上盖 $C_j y^{-j}$。所以两槽将高度从 $y+1\pm s$ 换到 $y$ 的费用 $O(1/y)$，先求一次 $y$ 导数再换的费用 $O(1/y^2)$。前因子除以 $t$ 后与一之差及其 $y\partial_y$ 导数为 $O(y/t)$。同一上盖也适用于 $J_{\dot F}$。

现在取
$$
              t=(N+h\Re z)x,\qquad y=h(\Im z)x,\qquad
              R=G_N(x),\qquad F=R^2 .
$$
此时 $t\,dF/dt=-\dot F$，该式在底空间算子范数成立，且 $dy/dt=y/t$。在 $J_F/t$ 上用全导数，额外两项为 $y\partial_y J_F/t-J_{\dot F}/t$。由 (5)–(6)，第一项消去两个高度的差，第二项消去中心微分。记 $\widetilde U_N(x,z)=J_F(t,y)/t$。于是
$$
 \boxed{\begin{aligned}
    \widetilde U_N-U_N&=O_{I,G,z}(1/h+h/N),\\
    x\partial_x\widetilde U_N
           &=-\frac{y+1}{t^2+(y+1)^2}\|\sqrt A\,G_N(x)v_N(x,z)\|^2
                    +E_F(t,y)+O_{I,G,z}(1/h+h/N).
 \end{aligned}}                                                     \tag{7}
$$
这里非负项的系数与 $h(\Im z)/(N^2x)$ 之比为 $1+O_{I,z}(1/h+h/N)$。

先置 $G=1$。因为 $\widetilde U_N$ 一致有界，(7) 对 $dx/x$ 积分得 (1) 首式。回到一般实 $G$，(5) 的末行和 Cauchy 不等式给
$$
         \|E_F(t,y)\|_{L^1(I)}\le C_{I,G,z}(h/N^2+h^{-1/2}).
$$
对 (7) 再积分即得一般的 (1) 首式，并有
$$
       \|x\partial_x\widetilde U_N+(\Im z)V_N\|_{L^1(I)}
                                    \le C_{I,G,z}(h^{-1/2}+h/N).
$$
$\widetilde U_N$ 一致有界，且正向变差趋零。可减去正向变差函数，得到一族有界非增函数，与 $U_N$ 一致之差趋零。有界单调函数的逐点子列收敛及支配收敛即给相对紧性。由 (7) 首行也得 (1) 的分布式。没有将 $V_N$ 作为一致可积族，允许它在某些 $x$ 聚成原子。

## 范围

当 $h$ 固定时，(6) 消去高度差所需的小量不再成立。$h/N$ 不趋零时，误差中的 $y/t$ 同样不一定趋零。此页取的区间恰为[截锥模谱 (2)](spectrum.md#结论)的 $1\ll\mathcal R_N\ll N$，用 $h=N/(2\mathcal R_N)$ 即可。
