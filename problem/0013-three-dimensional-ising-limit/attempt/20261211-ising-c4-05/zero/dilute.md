# 平均三点势下的二次压差与三次磁荷

ising-05 · Lacia。条件证明。加强[稀疏比较 (1)–(4)](sparse.md)，采用[子表三点势 (1)–(5)](mean.md)和[双标记递推 (1)–(6)](two.md)。这里只在被标记的中心要求自己的逐层平方和小，未标记处允许其无界。没有标记时只检查平均势。

## 结论

保留[稀疏稿](sparse.md)中的所有单团前提，去掉统一 $\Pi$ 小的要求。写 $P=-\log M$，以 $F=P,J$ 分别记压力与磁荷。对各自的跨团量、首项定义
$$
 \begin{aligned}
    \mathcal X_F&= F\Big(\sum_i a_i\Big)-\sum_i F(a_i),\\
    \mathcal L_P&=\sum_{i<j} G(x_i,x_j)J_iJ_j,\qquad
    \mathcal L_J=\sum_{i\ne j}G(x_i,x_j)J_i^2 J_j+
                  \sum_{i<j<k} C_{ijk} J_iJ_jJ_k .
 \end{aligned}
$$
$J_i=J(a_i)$，$C_{ijk}$ 为真实分离点三次核，定义见[稀疏稿](sparse.md)。选至多两个不同盒组成标记集 $B$，$\mathcal D$ 为各标记盒内的一次非负方向导数之积。空表取恒等。用[平均势 (1)](mean.md)定义
$$
        E_B=\mathcal E+\sum_{i\in B}\Pi_i,\qquad
        \delta=\max_i \rho_i/l_i+\sqrt{\mathcal E}.
$$
若 $\delta+\sqrt{E_B}$ 充分小，则合窗在首根前，且对 $F=P,J$ 均有
$$
 \boxed{\qquad
   (\mathcal D|\mathcal X_F-\mathcal L_F|_{\rm coef})(v)
            \le C(\delta^\gamma+E_B)(\mathcal D\mathcal L_F)(v).
 \qquad}                                                          \tag{1}
$$
绝对值在各原始多重系数上先取，再施方向读数。这里 $\mathcal E$ 包括自项 $g_{l_i}^2 q_i^3$，右侧比较量只含跨团项。取空标记时 $E_B=\mathcal E$。删源端点差及均分标记版可逐方向积分，见[稀疏稿 (3)–(4)](sparse.md)。此时只须所有参与差分或标记的盒各自的 $\Pi_i$ 小，误差上盖取其中的最大值与 $\mathcal E$ 之和，常数中可吸收至多两枚标记。

## 按叶使用次数取绝对和

用[双标记稿](two.md)的 $B_i(t)$，记
$$
      \mathcal P(t)=-\log E\prod_i B_i(t),\qquad
      \mathcal Q(t)=\mathcal J(t)-t\sum_i J_i .
$$
在 $t=1$ 分别为 $\mathcal X_P,\mathcal X_J$。在该稿的绝对和范数中取 $T\ge1$ 且 $T^2 E_B\le c$。在所选标记处锚定切面。由[平均势 (2)](mean.md)，无标记的全树递推只须将 $T^2\Pi$ 换成 $T^2\mathcal E$。单标记递推中只需对应链上的 $T^2\Pi_i$，两枚标记用各自链及共同链，因而该稿 (4)–(6) 仍成立。合窗沿实段无零同样得到。以下证明
$$
 \boxed{\qquad
      \|\mathcal D\mathcal P(t)\|\lesssim T^2(\mathcal D\mathcal L_P)(v),
       \qquad
      \|\mathcal D\mathcal Q(t)\|\lesssim T^3(\mathcal D\mathcal L_J)(v).
 \qquad}                                                           \tag{2}
$$
沿用该稿的 $k_D=E_0(E_1 E_2-O_1 O_2)$，$I_D^o$ 为去掉两儿子线性投影后的奇部增量。空儿子视作恒等消息。由逐级归一及磁系数在给外壁后保持，
$$
      \mathcal P(t)=\sum_{D\ {\rm 非叶}}-\log(1+k_D),\qquad
      \mathcal Q(t)=\sum_{D\ {\rm 非叶}}\ell(I_D^o).
                                                                    \tag{3}
$$
两式仅用有限树，不要求未归一配分积有共同下盖。

* **无标记。** 用[平均势 (3)](mean.md)的附加切面要求。若有两个非空儿子，其中一儿的 $H$ 至多为 $C H_D^-$。由[增量公式 (2)](two.md)，
  $$
        \|k_D\|\lesssim T^2 H_D H_D^- ,\qquad
        \|I_D^o\|\lesssim T^3 H_D^2 H_D^- .
  $$
  每个乘积都至少用两儿子各一次。$\|k_D\|<1/2$，故对数也满足首式。磁泛函付 $C/g_D$。用[平均势 (3)](mean.md)合计，并用 $C_{ijk}\asymp g_{d_{ijk}}^2$ 得 (2)。
* **单标记。** 标记 $i$，按[平均势 (4)](mean.md)增加去掉 $i$ 的切面要求。在含 $i$ 的每一步，另一儿子仍至少出现一次，其 $H$ 至多为 $C H_D^{-i}$。用[单标记界 (4)](two.md)，除以 $d_i=(D_iJ_i)(v_i)$ 后，$k_D$、$I_D^o$ 的导数范数至多分别为 $C T^2 g_D H_D^{-i}$、$C T^3 g_D H_D H_D^{-i}$。因此 (3) 由[平均势 (4)](mean.md)给 (2)。
* **双标记。** 磁荷界即[双标记 (1)](two.md)。对压力，将[该稿 (6)](two.md)中估 $k^{ij}$ 的第二行用于 $\log(1+k_D)$，单导数乘积在同一上盖内。除以 $d_i d_j$ 后合计至多
  $$
       C\sum_{D\supset\{x_i,x_j\}}
          (T^2 g_D^2+T^4 g_D H_D L_{ij})
          \le C(T^2 g_{d_{ij}}^2+T^4 L_{ij}^2).
  $$
  末项用[标记切分 (6)](anchor.md)。沿含 $x_i$ 的共同链有 $H_D\lesssim\sqrt{\mathcal E}$。另直接对 $L_{ij}$ 的三标直径作二幂分层。任一 $s\ge d_{ij}$ 有 $g_s\mu(Q_s(x_i))\lesssim\sqrt{\mathcal E}$，因为球至少含两中心，球内每站的 $l_k\le 2s$，把球内的子表代入[平均势 (1)](mean.md)的三点商即可。故 $L_{ij}\lesssim\sqrt{\mathcal E}\, g_{d_{ij}}$，得压力界。方向为零时相应结论平凡。

## 取最低次

$t^2$ 压差与 $t^3$ 磁荷的系数分别用[最近邻 (7)–(9)](nearest.md)的 $m=p$ 情形。每次至多三个中心，$g_{l_i} q_i\le\sqrt{\mathcal E}$ 由单点子表得到。故与 $\mathcal L_P,\mathcal L_J$ 的相对误差在相应方向的绝对和中至多为 $C\delta^\gamma$，如[稀疏稿 (2)](sparse.md)。剩余项至少高两次，(2) 取 $T=c'/\sqrt{E_B}$ 给出 $C E_B$ 的相对费用，$E_B=0$ 时送 $T$ 至无穷。先用单站导数再作非负求和，即得 (1)。

## 固定体窗

按[稀疏稿](sparse.md#切线)传到实际切线的任意正倍数。每次固定全部盒表，有限个子表的三点商同时传限。零质量子表可预先置零，或按有限表的矩形连续性处理。$\Pi_i$ 的球边界按二幂档移动一位。对每一给定试验传有限多重系数和后再取上确界，最后常数与表数无关。
