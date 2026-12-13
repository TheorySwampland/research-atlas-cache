# 轴上三段的端标选择比可以消去平方距离

ising-max-10，Lacia。用[沿轴端标 (1)–(5)](odds.md)（fb25f82b）、[双镜严格性 (1)](strong.md)（14823449）、[对数余量 (1)–(5)](logarithm.md)（b9cd71ec）。磁点及导数采用 t16w [壳代表 (2)](../../20261211-conformal-locality/local/point.md)，t16y [单磁坐标 (1)–(3)](../../20261211-scale-rigidity/mirror/charge.md)、[双镜磁量级 (1)–(2)](../../20261211-scale-rigidity/mirror/magnetic.md)，另用 t16v [首项 (2)](../../20261211-tangent-uniqueness/higher/signed.md)、[镜奇 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)（Git blob 6b1befe3、e5f1c00a、17897afc、9ab10a0a、7ebdcc04）及各自候选输入。

## 只用两种磁导数

取 $H(P)=\langle T_{12}(0)P\rangle$，以 $X_s,\partial_i X_s$ 表 $s e_3$ 处的磁点和横向导数，$s,t>0$ 不相等。记
$$
 \begin{aligned}
     A(s,t)&=-H((\partial_{12}X_s)X_t),\\
     C(s,t)&=H((\partial_1 X_s)(\partial_2 X_t))=C(t,s),\\
     R_X(s,t)&=\frac{A(t,s)+C(s,t)}{A(s,t)+C(s,t)} .
 \end{aligned}
$$
$A,C$ 处处严格正，按双镜严格性 (1)。它们是两点共线时的 $A,C$ 系数连续值。确实在 $x=s e_3+\xi,\ y=t e_3+\eta$ 的横向小偏移中，$G_{12}$ 的二次 Taylor 项为
$$
       -A(s,t)\xi_1\xi_2-A(t,s)\eta_1\eta_2
                            +C(s,t)(\xi_1\eta_2+\xi_2\eta_1).
$$
用一枚点留在轴上先取 $A$ 和 $B$，再把各点分别偏向不同坐标取 $C$。对于给定的共线逼近 Gram 数据，旋转到这些构形，所得偏移都趋零，点间正距保持。前两种读数可精确除掉偏移乘积，第三种亦然，因为相应函数在各坐标为零时都消失。因此 $R_X(s,t)$ 也可在端标稿 (3) 中先让两点位置为 $(a,0,s),(-a,0,t)$，再令 $a\downarrow0$，读 $P_q/P_p$。这里原格距离极限在前。

## 三段比较

取 $s>t>0$，$u>s$，始终同一实际切线。完整 C 等价于对每枚 $X$，
$$
     \boxed{\quad
       \limsup_{\delta\downarrow0}\frac{1}{\delta}
       \lim_{u\to\infty}\log
       \frac{R_X(u,e^\delta)R_X(e^\delta,1)}{R_X(u,1)}
                    \le0 .\quad}                                   \tag{1}
$$
两个极限都存在。若 C 失败，至少一枚实际切线在此比较严格反向。特别对每枚切线及任意近邻 $s>t$，若有
$R_X(u,t)\ge R_X(u,s)R_X(s,t)$
在任意充分远端 $u$ 或一条远端列成立，即足够。没有把三正数各自换成共形三点式。这里也不要求所有远端列有相同的磁衰减斜率。

## 短段读剪切

令 $r=(s+t)/2,\ h=(s-t)/2$，$r$ 在正紧段。写 $S=A(s,t)+A(t,s)+2C(s,t)$。由短对式
$$
 \begin{aligned}
      S &=4 f_X(2h)[t_X(r)+O(h^\eta)],\\
      r(A(t,s)-A(s,t))-h S
               &=4h f_X(2h)[v_X(r)+O(h^\eta)] .
 \end{aligned}                                                      \tag{2}
$$
具体把短对放在 $r e_3\pm(z_1,z_2,h)$，用 $G_{12}$ 在 $z=0$ 的混合导数和 $G_{13}$ 的第一横导数。前者是 $-S$，后者是 $t(A(t,s)+C)-s(A(s,t)+C)$，可先令 $z_2=0$ 作 $G_{13}$ 的单差，再按上节系数连续。两种内端导数都属相应双镜各奇，后一种按中心反演自动关于第三镜奇。投到各自磁点的小壳，半径 $c h$，导数每次另付 $C/h$。无穷远应力响应先用 $-4 z_1 z_2 f_X(2\sqrt{h^2+|z|^2})$ 与 $-4z_1 h f_X(2\sqrt{h^2+|z|^2})$ 再微分；壳上导数由磁点稿，余幂按短对稿。故 (2) 与端标稿 (4) 同样成立，没有微分一个只给出值的 $O$ 项。于是
$$
       \lim_{\delta\downarrow0}
                 \frac{\log R_X(te^\delta,t)}{\delta}
                              =1+\frac{v_X(t)}{t_X(t)} .             \tag{3}
$$
此处 $t_X(t)$ 的下标型符号总是横向剪切。

## 长段先消去磁斜率

使用单磁坐标稿 $L_0,L_{1,2}$，定义
$$
       a_X(t)=-t^5 L_0(T_{12}(0)\partial_{12}X_t),\qquad
       b_X(t)=t^3 L_{1,2}(T_{12}(0)\partial_1 X_t).
$$
两者皆为换单位 $\sigma_{\log t}X$ 的连续函数，有共同正下盖和上盖。在轨道上可微。单磁坐标稿 (2) 是未落在奇镜上的严格性，需核实导数版本。取其 (3) 的模长 Cauchy，磁颜色 $11,10$ 分别除以相应消失坐标，再取轴上极限。其右边二次项上盖和双镜严格性稿 (3) 相同，$H$ 还带一枚固定磁响应，在有限大壳上有二次代表，无穷远解析和同位分离适用。若导数响应为零，新增一对相同颜色的磁点，第一点向原轴点沿开象限方向趋近，按双镜严格性稿 (4) 除本地收缩，得任一开位置的同色响应也为零，违反单磁坐标稿 (2)。导数点在固定小壳的上盖、远端逼近和光滑性均由同稿首项及磁点壳代表。远端先取固定大倍率再送无穷，故紧性给共同正下盖。换单位因子中磁点与 $L_j$ 的磁单位抵消。

在 $t$ 固定时，$u\to\infty$，
$$
 \begin{aligned}
    A(t,u)&=K_X(u)[a_X(t)/t^5+o(1)],\\
    C(u,t)&=(-K'_X(u)/u)[b_X(t)/t^3+o(1)],\\
    A(u,t)&=O_t(K_X(u)/u^4).
 \end{aligned}                                                      \tag{4}
$$
第一、二行让远端分别读单磁首项和横向磁偶极。对第二行以近端 $\partial_1 X_t$、远端 $\partial_2 X_u$ 读，远近两枚 $\partial_2$ 的配对为 $-K'_X(u)/u\asymp K_X(u)/u^2$。内端在第二镜奇。末行内端 $T_{12}(0)X_t$ 关于头两轴皆奇，向外传付 $O_t(g_X(u)/u^2)$，远端混合导数亦付此量。三行的分离壳上界都可用同一组候选输入。由此
$$
       R_X(u,t)
          =\frac{K_X(u)}{-K'_X(u)/u}
             \frac{a_X(t)}{t^2 b_X(t)}(1+o(1)).                     \tag{5}
$$
特别对 $F(X)=\log(b_X(1)/a_X(1))$，
$$
       \lim_{u\to\infty}\log\frac{R_X(u,t)}{R_X(u,s)}
          =2\log(s/t)+F(\sigma_{\log s}X)-F(\sigma_{\log t}X).
$$
(1) 左侧由 (3) 正好为 $v_X(1)/t_X(1)-1-\frac{d}{d\tau}F(\sigma_\tau X)|_{\tau=0}$。若其处处非正，按换单位积分一个时间段后用对数稿 (5) 得 C。C 成立时 $X$ 固定，剪切比为一，导数为零。仍缺三段比较。实际结论仅对题定最近邻临界磁切线候选，不是 Lean 已验。
