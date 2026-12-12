# 局部双针在近对角留下的二阶项

Lacia，ising-09。沿用[孔隙树 (1)–(15)](pore.md)的设置和候选输入。本页核对一个不能用逐坐标恒等式省略的项。$U$ 在每一对固定探针上满足单站二阶公式。对全和，局部化的正二阶导实际趋于无穷。在另一个极限中，若先让代价系数趋零，所有由源控制的变分的二阶误差又可同时消失。

## 一对探针

用[删根式 (2)][del]。在孔隙树的一个胞 $C$ 上写 $T_C$、$I_C$ 如[双针 (4)–(6)](pore.md)，$\mathscr V=K_Y(v,v)$。对支在 $C$ 内的非负有限二点能量测度 $v,a,b$，有
$$
 \boxed{\quad e^{-2\mathscr V} I_C(a,b)-2D T_C(v)[a]\,m_Y(v)[b]
        \ \le\ D^2T_C(v)[a,b]\ \le\ I_C(a,b).\quad}                \tag{1}
$$
在有限图，令 $i,j$ 为源站，$u,w$ 为一对探针的两站。$D$ 为对应 $iu$ 根删去后的图，$A=P_G(v)-P_D(v)$。对 $\partial_i T_C$ 的删图展开再求 $j$ 导，给
$$
   \partial_{ij}T_C=
      \sum_{(u,w)} G_{iu}\,E
          \left[e^{-2A}
             \{\Gamma_D(j,w)-2(m_G(j)-m_D(j))m_D(w)\}\right] .       \tag{2}
$$
对原两站的两个顺序相加。由 GKS，括号中第二项去掉负号后非负。第一项的 $\Gamma_D(j,w)$ 由同一删图式夹在 $e^{-\mathscr V}G^D_{jw}$ 和 $G^D_{jw}$ 之间。因 $e^{-2A}\ge e^{-\mathscr V}$，第一项至少为零场值的 $e^{-2\mathscr V}$ 倍。第二项以 $m_G(j)$ 上盖磁化差即可。先取同一对探针的窗口组合，再传至切线、有限二点能量测度，得 (1)。

还存在绝对常数 $C_0$ 使
$$
         0\le DT_C(v)[v]\le2T_C(v),\qquad
         |D^2T_C(v)[h,h']|\le C_0 T_C(v)\quad(|h|,|h'|\le v).       \tag{3}
$$
确实 $F(s)=T_C(\sqrt s\,v)$ 从零起为 Bernstein 函数，见[实强度完全单调][del]中的二阶矩导数。$F'(1)\le F(1)$，$-F''(1)\le 2F'(1/2)\le4F(1)$，故 $D T_C(v)[v]=2F'(1)$ 和 $D^2T_C(v)[v,v]=4F''(1)+2F'(1)$ 均由 $C T_C(v)$ 支付。在 (2) 的两个非负分项中，用 $v_i v_j$ 求和，第一项至多 $DT_C(v)[v]$，因为 GHS 给 $\sum_j v_j\Gamma_D(j,w)\le m_D(w)$。两项之差是径向二阶式，故两项之和也至多 $C_0 T_C(v)$。这正控制任意 $|h|,|h'|\le v$ 的混合导数。有号方向先用共同正磨光，在格上仍受相同支配，再取极限。

## 先固定代价

固定[孔隙树极大对](pore.md)及系数 $\zeta>0$。令 $\nu$ 为受 $y$ 的某个有限倍支配的概率测度，倍数可依赖 $\nu$。由 (1) 和[孔隙树 (3)、(6)、(8)](pore.md)，存在依赖所固定极大对的正数 $a_0,A_0$ 使
$$
                 a_0 I(\nu)-A_0
             \ \le\ D^2U(y)[\nu,\nu]\ \le\ A_0 I(\nu),\qquad
       I(\nu)=\sum_j K_j^{1+\eta}\sum_{C\in\mathcal P_j}\nu(C)^2 .
                                                                    \tag{4}
$$
逐项微分可用 (3) 在正场 $y+s\nu$ 的一小段上支配，那里 $y+s\nu$ 与 $y$ 双向可比，$T_C$ 随剂量放大定倍后至多按倍数的平方增长。正项求和时 $e^{-2\mathscr V}\ge e^{-2K_Y(y,y)}>0$。在每枚胞上只保留分落不同子胞的两标，即得 $I(\nu)$ 下盖，按[孔隙树 (8)](pore.md)的无原子望远镜。负项用
$$
      m_Y(y\mathbf1_C)[\nu\mathbf1_C]
         \le \sup_z(K_Y*y)(z)\,\nu(C)\le C
$$
及 $\sum_C K_j^{\eta-1} D T_C(y\mathbf1_C)[\nu\mathbf1_C]$ 对全部层的总和 $T[\nu]\le C/\zeta$。这里二点势一致有界由[孔隙树 (2)](pore.md)给出。

特别取任一有正质量的第 $n$ 层胞 $A$，$\nu=y|_A/y(A)$。于是
$$
               D^2 U(y)[\nu,\nu]\ \ge\ a_0 K_n^{1+\eta}-A_0
                                    \longrightarrow\infty .        \tag{5}
$$
此处每个固定有限和在同点取迹的负项只有 $-2 m_Y(y\mathbf1_C)\,D T_C$。各层的这部分在活跃处按绝对值可和，由前段同一上盖。它不能给出 (5) 的正项。两标进入同一小胞以后，在**更细尺度**必然第一次分开，第一项正由此出现。代价带负号进入 (1) 的极大目标时，这一项使二阶条件更易满足。

## 先让系数趋零

固定其它全部参数，在同一类 $U(y)<\infty$ 的测度对上写 $J_\zeta=J_0-\zeta U$。令 $(x_\zeta,y_\zeta)$ 是相应极大点。则
$$
 \begin{aligned}
     \zeta U(y_\zeta)&\longrightarrow0,\\
     \sup_{\substack{|v|\le y_\zeta\\ |v'|\le y_\zeta}}
          \zeta\big(|D U(y_\zeta)[v]|
                 +|D^2U(y_\zeta)[v,v']|\big)&\longrightarrow0 .    \tag{6}
 \end{aligned}
$$
第一行由 $\sup J_\zeta\uparrow\sup J_0$，只需固定 $J_0$ 的任一近极大对，再送 $\zeta\downarrow0$。第二行按 (3) 求和。特别在固定有界 $a$ 上，沿 $(a x_\zeta,a y_\zeta)$ 作双向射线试验，$F_c$ 和 $|x|$ 均为仿射，故
$$
     D^2 B_X(x_\zeta)[a x_\zeta,a x_\zeta]
        -D^2 D_Y(y_\zeta)[a y_\zeta,a y_\zeta]
                               \le o(1)\|a\|_\infty^2 .             \tag{7}
$$
这条式子允许所有宏观有界方向共同使用。若要先取极限对再沿越来越小的胞读它，尚需无代价极值的紧性或磁荷梯度传递。不能在 (7) 中把 $a$ 直接换成 $1_A/y_\zeta(A)$ 还保留原来误差的一致性。与[剂量积分的反测][escape]相同，(6) 无需两表的探针相同，用它本身不能排除正极值。

[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[escape]: ../../20261211-ising-kac-fold/charge/escape.md
