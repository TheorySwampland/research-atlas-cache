# 齐次长方最近邻的真实临界面二阶展开

## 主结论

采用[二阶稿](curvature.md)的记号和前件，并采用[长方平台](plateau.md)、[局部屏蔽与热磁点值](shield.md)、[正接触](contact.md)和这些稿件所引候选前件。取题定临界各向同性点附近所有正最近邻齐次模型，
$$
 J_j=\beta_c+h+d_j,\qquad \sum_{j=1}^3d_j=0,\qquad
                         t=\max_j|d_j| .
$$
真实相界以开始有自发磁化的 $h$ 为准。存在 $\zeta>0$，一致有
$$
              \boxed{\quad h_c(d)=-\mathcal H(d)/6
                                         +O(t^{2+\zeta}).\quad}     \tag{1}
$$
$\mathcal H$ 是[差分稿 (5)–(6)](difference.md)中取常量长方改键的绝对可和二次型。这里不对 $J$ 假设斜镜。因而二阶稿第 5 节在真实相界上的加强也适用于全部齐次长方模型，包括热偏移在原单位中有界的比较。另由[裸点](atomic.md)和[实场点值](atomfield.md)给出相应互离点比较。这里是原点处带幂余项的二阶 Peano 展开，没有推断邻域上二阶连续可微。没有解决 C。

证明使用[增强面直线法](defect.md)的行列式思想，但取两端都是一整条平均磁源。平台在横向与纵向可能相差一个幂，普通单点源的论证缺少斜镜给的横向下界。把长边上的宽度放到**源**中，每条纵线只与自己比较。所需步数也只到裸红外界能看见的距离，不需要推出真正的轴向长程序。

## 1. 在比热长度稍短的尺度上取得行列式

由[无斜镜分隔](barrier.md)，只需排除
$\Delta=h_c(d)+\mathcal H(d)/6\ge t^{2+\zeta}$ 的趋零列，$\zeta$ 取二阶稿第 4 节的充分小数。若有这种列，沿用[长方平台](plateau.md)的 $R,\kappa$，$\Delta\mathcal T_R\asymp1$。在
$$
         h_-=h_c(d)-\Delta/2\le h\le
          h_+=h_c(d)-\Delta/4
$$
全部模型上有一张共同的高相关盒。可重编号使长边第一方向的半长至少 $R^{1+\kappa/4}/2$，第二方向半长至少 $R/(1+\log R)^C$。盒中轴对称点的相关下界为 $c q_R/(1+\log R)^3$，$q_R=g_R^2$。本段模型都在真实次临界，沿段各向耦合同时以速率一增加。

取
$$
      r=\lfloor R^{1-\epsilon}\rfloor,\qquad
      0<\epsilon\ll\kappa
$$
固定。在 $r$ 的任一固定倍数以下，全部模型由二阶稿 (9) 满足[局部屏蔽](shield.md)的前件，因为 $T_n|h+\mathcal H(d)/6|$ 统一足够小，而其余项有正幂衰减。用 $\epsilon/2$ 可容纳 $r$ 的任意固定倍数。该稿 (1)–(2) 及第 5 节给[正接触稿](contact.md)所需的全部几何与一对磁标的非退化。具体地，在一枚边长 $r$ 的第二方向粗边 $ab$ 的中点附近取一个很小固定比例的热盒，$U_{ab}$ 为盒内全部最近邻键自旋乘积的和。正接触稿中外盒的半宽可取 $4r$，其内热盒的比例按该稿在足够小固定值处确定。热盒外一对固定分离、与热盒保持固定比例距离的磁标 $p,q$，在当前全格有
$$
     \operatorname{Cov}_{J}(U_{ab},\sigma_p\sigma_q)
            \ge c r^3 p_r q_r=c\mathcal T_r q_r
$$
由局部屏蔽稿 (2) 逐项相加。正接触稿 (2) 用于任意两端 $x,y$ 皆在外盒之外的外键，给
$$
 \operatorname{Cov}_{J}(\sigma_x\sigma_y,U_{ab})
 \ge \frac{c\mathcal T_r}{q_r}
    |G_J(x,a)G_J(y,b)-G_J(x,b)G_J(y,a)| .                          \tag{2}
$$
该式同样在外图为足够大有限自由盒时成立，参考图仍取当前全格。选所有粗边平行、起点在 $r\mathbb Z^3$ 时，可使各自的内热盒互不相交。故其协方差之和由全体键求导上盖。以下在有限自由盒先积分，再耗尽。有限次求和的行列式非负，可用 Fatou；坐标单调只在无限格使用。

## 2. 对准长边的条源

取
$$
 W=\lfloor R^{1+\kappa/4}/(4r)\rfloor,\qquad
 N=\lfloor R/(2r(1+\log R)^C)\rfloor .
$$
两者都趋于无穷。以下位置写整数粗格坐标，实际要乘 $r$。把变化参数换成 $z=\mathcal T_r(h-h_-)$，全幅
$$
                     D=\mathcal T_r\Delta/4
                            \ge c R^{-\epsilon y_+}.
$$
取两组源在 $(i,0,0)$ 与 $(i,n,0)$，$1\le i\le W$ 上各均匀。置
$$
 \begin{split}
 u_z(j,w)&=\frac1{W q_r}
       \sum_{i=1}^W G_{J(z)}\big(r(i,0,0),r(w,j,0)\big),\\
 H_z(j)&=\frac1W\sum_{w=1}^W u_z(j,w).
 \end{split}
$$
由坐标反射比较，$u_z(j,w)$ 随 $j\ge0$ 非增。由 GKS 随 $z$ 非减。由[裸点 (1)](atomic.md)及平台下界，
$$
        H_z(j)\le C\quad(j\ge1),\qquad
        H_0(N)\ge c q_R/(q_r(1+\log R)^3)=:a_R.                   \tag{3}
$$
这里 $a_R\ge c' R^{-2\epsilon\beta_0}(1+\log R)^{-3}$，$\beta_0<3/4$。

对整数 $n\ge256$ 记 $A_n=\lceil9n/16\rceil,\ B_n=\lfloor13n/16\rfloor$。则
$$
 H_t(n)-H_s(n)
       \ \ge\ c W\int_s^t [H_z(A_n)-H_z(B_n)]^2\,dz,
                             \qquad 0\le s<t\le D .                \tag{4}
$$
证明时取每个 $w=1,\ldots,W$，用纵线 $(w,j,0)$ 上 $j=\lceil n/8\rceil$ 至 $n-\lceil n/8\rceil$ 的相邻粗边。其外盒不碰任何源。对每条粗边，将 (2) 对两端源位置独立平均，再取行列式绝对值，按双线性及三角不等式得到下界。除以参数单位 $\mathcal T_r$ 和二点单位 $q_r$ 后正好为常数乘相邻两向量的行列式绝对值，向量为
$$
                       (u_z(j,w),u_z(n-j,w)).
$$
对每个 $j$，向量至少一个分量 $\ge U:=u_z(A_n,w)$。起点第一分量 $\ge U$、第二分量 $\le V:=u_z(B_n,w)$，终点相反。故行列式绝对值沿线相加至少
$$
        (2/\pi) U^2 (\arctan(U/V)-\arctan(V/U))
                               \ge c (U-V)^2.
$$
用第一象限角差与正弦比较，$U=0$ 时结论平凡。对 $w$ 求和再用 Jensen 得 (4)。**这里的 $W$ 没有被端点的两次平均抵消**。两份平均已经留在每根纵线的向量中，$W$ 来自互不重叠的热盒。

## 3. 只需传播有限次

取 $n_0=\lfloor3N/2\rfloor$，$n_{j+1}=\lceil4n_j/3\rceil$。则 $A_{n_0}\le N$ 且 $A_{n_{j+1}}\le B_{n_j}$。取最小 $k\ge1$ 满足 $r B_{n_{k-1}}\ge R^4$，故 $k=O(\log R)$，$r B_{n_{k-1}}\le C R^4$。把 $[0,D]$ 均分成 $k$ 段，端点 $z_j=jD/k$。由 (3)–(4) 及增键单调，
$$
 H_{z_{j+1}}(B_{n_j})\ge H_{z_j}(A_{n_j})
                                      - C\sqrt{k/(W D)} .
$$
相加给
$$
      H_D(B_{n_{k-1}})\ge a_R-C k^{3/2}(WD)^{-1/2}\ge a_R/2 .
                                                                    \tag{5}
$$
最后一步用 $W\gtrsim R^{\kappa/4+\epsilon}$。只须
$\kappa/4>\epsilon(y_+-1+4\beta_0)$，可一开始如此选 $\epsilon$。

另一方面，齐次长方模型的二维横坐标反射单调给
$H_D(B)\le G_{J(h_+)}(0,rB e_2)/q_r$。记 $L=rB_{n_{k-1}}$。由[长方平台稿的红外证明](plateau.md)，真实次临界 Fourier 密度 $\le C |k|^{-2}$，故
$$
    L G_{J(h_+)}(0,L e_2)
       \le C\sum_{|j|\le2L}\left(1-\frac{|j|}{2L+1}\right)
                             G_{J(h_+)}(0,j e_2)
       \le C'(1+\log L).
$$
首步用轴单调。末步对横动量先积分，费用 $C(1+|\log |k_2||)$，再对纵动量用 Fejér 核 $\le C\min(L,(L k_2^2)^{-1})$。这与 (5) 给出的 $G_{J(h_+)}(0,L e_2)\ge c q_R/(1+\log R)^3$ 矛盾，因为 $L\ge R^4$、$q_R\gtrsim R^{-2\beta_0}$。于是大正误差也不可能，(1) 得证。

此处不需要在新模型上预设任意大尺度的各向同性、近临界极限存在或正场五点不等式。热接触只在短于第一热出窗一个任意小幂的尺度使用，而后续传播只让外端退远。

