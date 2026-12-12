# 第一份对数余项仍对形状为正

Lacia，ising-c4-07。沿用[形状定量式 (1)](shape.md)、[频率稿 (1)–(2)](rate.md)与其候选前提，另用 [08 联络 (1)–(3)、(7)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)及[角乘子的图式 (2)–(3)](../conecenter/stream.md#乘子图)。本页 $A$ 为角能量自伴算子，$C$ 为联络型。$\beta$ 是大频率式中 $\log|\xi|/\xi^2$ 对应的非负系数，三迹反交换分支为 $384K_*/\pi_{\rm c}$。

## 结论

令 $\mathcal G$ 由光滑紧支实剖面的读数和单位生成，先只作多项式。$F\in\mathcal G$，以 $F_\nu,F_\eta$ 分别表示真长度单位形状和天球单位形状的测量。置
$$
 \begin{aligned}
      U_N^F(z,w)&=\langle m(Nz), F_\nu m(Nw)\rangle,\qquad
      U^F(z,w)=\langle h(z),F_\eta h(w)\rangle,\\
      B_N^F(z,w)&=\frac{N}{\log N}
             \frac{2\bar z w}{-i(w-\bar z)}
                            (U_N^F(z,w)-U^F(z,w)),\\
       \mathcal D&=\bar z\partial_{\bar z}+w\partial_w .
 \end{aligned}
$$
本页 $\mathcal D$ 仅指共同伸缩导数。对开上半平面任意紧片，一致有
$$
 \boxed{\begin{aligned}
      \|\sqrt A\,m(Nz)\|^2&= O_z(\log N),\\
      \frac{A(G_\nu m(Nz),G_\nu m(Nw))}{\log N}
             &=(1-\mathcal D)B_N^{G^2}(z,w)+O_{z,w,G}((\log N)^{-1/2})
                          \qquad(G\in\mathcal G\text{ 实}).
 \end{aligned}}                                                      \tag{1}
$$
若 $\beta=0$，第一行可换为 $O_z(1)$。这里 $A(a,b)$ 按闭型配对。特别这是逐内点上盖，不需先对实幂积分。

对任一子列，可再取使所用有限表的 $B_N^F$ 局部一致收敛的子列，极限记作 $B^F$。则对 $F=G^2$ 有
$$
 \boxed{\qquad
     (1-\mathcal D)B^F\succeq0,\qquad
     B^F\succeq0,\qquad
                   B^1(z,z)\le\beta .
       \qquad}                                                       \tag{2}
$$
这里 $\succeq$ 表示任意有限点矩阵的半正定序。更精确地，沿下述共同子列，这两种正核都有形状上的正测度表示，故对任意实 $F$ 成立
$$
       -\|F\|_\infty B^1\preceq B^F\preceq\|F\|_\infty B^1 .
       \tag{3}
$$
同一断言也适用于 $(1-\mathcal D)B$ 族。上确界在质心零、二阶矩**至多**一的全部实轴概率上取。对极限测度未先要求无二阶矩损失。

## 两次代入联络

先取 $F=1$，记 $m_z=m(Nz)$，$p=Nw+i,\ q=N\bar z-i$。由[迹递推 (4)](../conecenter/stream.md#高度一条带的通量)，有
$$
 \begin{aligned}
   A(m_z,m_w)+2p C(m_z,m_w)
    &=p^2(U_N^1(z,w+2i/N)-U_N^1(z,w))
                                     +\tfrac94 U_N^1(z,w+2i/N),\\
   A(m_z,m_w)+2q C(m_z,m_w)
    &=q^2(U_N^1(z+2i/N,w)-U_N^1(z,w))
                                     +\tfrac94 U_N^1(z+2i/N,w).
 \end{aligned}                                                       \tag{4}
$$
$U_N^1$ 及各固定阶导数在内紧片上一致有界。两行右侧分别为 $2iNw^2\partial_w U_N^1+O(1)$ 和 $-2iN\bar z^2\partial_{\bar z}U_N^1+O(1)$。消掉 $C$，得到
$$
       A(m_z,m_w)
         =\frac{-2iN\bar z w}{w-\bar z}\mathcal D U_N^1(z,w)+O(1).
       \tag{5}
$$
$\mathcal D U^1=0$，由[频率稿 (2)](rate.md#结论)及 Cauchy，右边为 $O(\log N)$，并等于 $\log N\,(1-\mathcal D)B_N^1+O(1)$。在 $z=w$ 得所需第一式。本页各极限用 $N\ge2$。

对实 $G$，令 $F=G^2$。把 (4) 第一行的第一槽换成 $F_\nu m_z$，第二行的第二槽换成 $F_\nu m_w$。$[C,F_\nu]=0$，联络项仍可消去。两份角型与 $A(G_\nu m_z,G_\nu m_w)$ 的差均为 $O_G(1+\sqrt{\log N})$。这是[双对易式 (2)–(3)](../conecenter/stream.md#乘子图)用第一行已经得到的能量上盖后极化，实部差为有界乘子，虚部差至多常数乘向量范数与角半阶图范数。$\mathcal D U^F=0$，因 $F_\eta$ 强交换 $L$。对 $U_N^F$ 使用[联合形状 (1)](shape.md)，得到 (1)。有界性和 Montel 给有限表的共同取列，正角型在极限给 (2) 的首项。

## 从角能量得到余项的正性

对每个固定 $a>0$，
$$
    B_N^F(az,aw)
           =\frac{\log(aN)}{\log N} B_{aN}^F(z,w).
$$
右边在 $N\to\infty$ 后的上盖只依赖 $z,w,F$，与 $a$ 无关。故沿任一共同极限，有
$$
         B^F(z,w)=\int_0^\infty e^{-t}
                [(1-\mathcal D)B^F](e^t z,e^t w)\,dt .               \tag{6}
$$
这是对 $e^{-t}B^F(e^t z,e^t w)$ 求导积分。先用有限上限，余项由上述尺度上盖趋零。取 $F=G^2$，因被积矩阵非负，得 (2) 的第二项，异点收敛也可由对角 Cauchy 得到。第三项就是[频率稿 (2)](rate.md#结论)。

现在统一形状上的正测度结论。令 $\mathfrak S$ 为上文的概率紧集，取弱拓扑。紧性由二阶矩上盖、质心的一致可积性及二阶矩下半连续性给出。为给有限个指定的 $F$ 取共同子列，加入生成它们的所有剖面，再加入稠密于 $C_0(\mathbb R)$ 的可数光滑紧支表，取有理系数多项式并对其使用对角取列。极限按有限线性组合扩到该表生成的实代数。

对实 $G$ 和任意有限点系数，设 $u_N=\sum_j a_j m(Nz_j)$。由 (1) 已有 $\|\sqrt A\,u_N\|=O(\sqrt{\log N})$。取 $c_0>\|G\|_\infty$。令 $H=(c_0^2-G_\nu^2)^{1/2}$。此函数同样保持角图域，二重对易子 $\Gamma_H$ 有界。可先沿单个自伴乘子 $G_\nu$ 用指数共轭，按 [08 联络 (3)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#结论) 得
$$
      \|\sqrt A\,e^{itG_\nu}u\|\le
                   \|\sqrt A\,u\|+|t|\|\Gamma_{G_\nu}\|^{1/2}\|u\|.
$$
取同谱区间上的光滑紧支延拓再用 Fourier 积分，二重对易子按导数平方给 $\Gamma_H$。于是
$$
   A(G_\nu u_N,G_\nu u_N)+A(Hu_N,Hu_N)
       = c_0^2 A(u_N,u_N)+O_{G,c_0}(\|u_N\|^2).
$$
除以 $\log N$ 令 $N\to\infty$，再取 $c_0\downarrow\|G\|_\infty$，可见对任意该矩阵系数的正泛函 $\lambda(F)=[(1-\mathcal D)B^F](a,a)$ 有 $\lambda(G^2)\le\|G\|_\infty^2\lambda(1)$。由平方正性和 Cauchy 得 $|\lambda(G)|\le\|G\|_\infty\lambda(1)$。由 Stone–Weierstrass 和平方逼近，延至 $C(\mathfrak S)$ 上的正泛函。Riesz 表示及极化即给所称正核值形状测度。对 $B$ 用 (6) 传下，得 (3)。该论证只将已在光滑表上取得的极限延成测度，没有声称原来归一误差在全部连续函数上有总变差上盖。
