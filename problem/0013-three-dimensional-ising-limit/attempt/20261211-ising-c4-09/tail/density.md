# 按原质量的中间尺度密度截取时恢复首球和整胞比较

Lacia，ising-09。采用[整球删除 (1)–(5)](../diffuse/first.md)、[原质量三次量 (1)](../packet/transfer.md)、[原质量预留 (1)–(4)](../entropy/reserve.md)、[低密度覆盖](../diffuse/volume.md#一次覆盖全部低密度细胞)及其候选输入。这里只查在一类空间截断下如何使用原来的**局部小荷前提**。新增密度因子的一阶移动代价和选权紧性须另核。本页没有断言能在全部空间恢复原来的细球一致小荷。

## 截断型费用和沿列前提

取 $r_i=2^{-i}$，$g_i^2=K_X(r_i)$，$R_i=2^{-\lfloor i/20\rfloor}$，球用最大范数。$P$ 为宽 $r_i$ 的平移收费胞，$o_P$ 为胞心。取固定非负光滑函数 $\psi$，在 $B_4(0)$ 为一，支在 $B_8(0)$。置
$$
      D_i(v;z)=R_i^{-3}\int \psi((y-z)/R_i)\,dv(y).
$$
取光滑非减 $0\le\chi\le1$，在 $[0,1]$ 为零，在 $[2,\infty)$ 为一。把[原质量预留](../entropy/reserve.md)中的两笔非线性原质量费换成
$$
 \begin{aligned}
 S^\chi(v)&=\sum_i a_i g_i^q\,\mathbb E_i\sum_P
                  \chi(D_i(v;o_P))\,v(P)^{q+1},\qquad q>2,\quad a_i\to\infty,\\
 \Theta^\chi(v)&=\kappa\sum_i\theta_i g_i^2\,\mathbb E_i\sum_P
                  \chi(D_i(v;o_P))\,v(P)^3,\qquad
                    \theta_i\downarrow0,\quad\kappa>0 .
 \end{aligned}                                                       \tag{1}
$$
只在局部首球证明中，也可把 $S^\chi$ 同胞项的乘子换成其它形式，只须保留下文 (3) 的条件性上盖。

按[整球删除稿](../diffuse/first.md)假定给出原质量体密度列 $\mu_n$，$h_n=\mu_n/t_n$，$t_n\to0$，满足其 (1) 的全部删减比较。代价中 $S^\chi$ 的系数固定严格正；强表价格中的 $\Phi_i$ 在每个 $e>0$ 上有 $\inf_i\Phi_i(e)>0$，如原预留稿的固定正幂价。另保留一笔 $\beta_i\ge c(1+i)^{-p_0}$ 的强表三次价，$0<p_0<1/3$。假定原质量与强表总价有界，$\mu_n\Rightarrow\mu\ne0$，有共同有界支撑及三点能量尾紧。几乎每份固定平移的胞壁均无 $\mu$ 质量。这里与原稿一样把有界密度和相应测度记为同一符号。

由于 (1) 的每一项对正源非减，[整球删除稿 (2)–(3)](../diffuse/first.md)逐字适用，特别
$$
 \begin{aligned}
     b_Y(\mu_n)&\ge d_0>0\qquad(\mu_n\text{ 几乎处处}),\\
     \Phi_i\big(g_iQ_X(h_n|_{B_{r_i/4}(z)})\big)
                            &\le C g_i\mu_n(B_{2r_i}(z)) .
 \end{aligned}                                                       \tag{2}
$$
这里和下文的 $C$ 独立于 $n,i,z$，还可统一于原预留稿的 $\theta$、奖励权和 $\beta$。$b_Y$ 下盖及以下 $DS^\chi$ 的上盖只需删减有限前缀，给每项取非负导数下盖，不需预先许可对无穷和求导。

## 局部好点

固定大常数 $A>2$。除去一份 $\mu_n$ 零集后，若 $y$ 满足
$$
              \mu_n(B_{R_i}(y))> A R_i^3 ,
$$
则在宽度 $r_i$ 的所有收费胞中，只要 $P\ni y$，就有 $\chi(D_i(\mu_n;o_P))=1$。由沿子源的删减比较，
$$
        g_i\mu_n(B_{r_i/4}(y))\le C a_i^{-1/q}.                    \tag{3}
$$
确实 $DS^\chi$ 的质量槽对该点至少贡献 $c a_i g_i^q\mu_n(B_{r_i/4}(y))^q$，用同胞概率下盖，密度槽只需舍去。上盖来自 $L$ 的质量 Lipschitz 常数。所有层只并可数个零集。

给定充分大的 $J$，令 $G_{n,J}$ 为对每个 $i\ge J-10$ 都有上述严格密度下盖且满足 (3) 的点集。对所有 $i\ge J$ 和所有点 $z$，
$$
           g_i Q_X(h_n|_{G_{n,J}\cap B_{r_i}(z)})
                          \le e_i,\qquad e_i\downarrow0 .          \tag{4}
$$
若所读球内没有好点质量则左边为零。否则取其中一好点 $y$。用 (3) 的层号 $i-6$，包含 $B_{8r_i}(z)$，得 $g_i\mu_n(B_{8r_i}(z))\le C a_{i-6}^{-1/q}$。在 (2) 取层号 $i-2$，便连**原强表**在该球内的归一荷也趋零。用固定倍滑动幂及 $\inf_i\Phi_i(e)>0$ 对每个 $e>0$ 成立，取非增包络即可。此 $e_i$ 可先于 $\theta,\beta$ 和奖励权选定。

## 例外质量只付一次

[分盒总荷 (4)](../exchange/cut.md)给 $T_j(h_n)\le C(1+j)^{p_0}$。沿 $s\mu_n\le h_n$ 先传固定 $s$，再令 $s\to\infty$，同一上盖对几乎每套格的 $\sum_C Q_X(\infty\mu|_C)$ 成立。由此
$$
                                 \mu\perp dz .                     \tag{5}
$$
若有绝对连续部分，取体积正的集合 $E$ 及 $c>0$ 使 $\mu\ge c\mathbf1_E dz$。充分细层上，至少 $c_E 2^{3j}$ 枚胞有固定比例的 $E$ 体积。把一份归一至质量 $c'/g_j$ 的均匀限制测度放在每胞的 $E$ 中，三点直径能量至多质量，只需 $c'$ 小且用滑动幂。故[三次容量 (1)](../../20261211-scale-rigidity/capacity/continuum.md)及[固定剂量传递 (6)](../diffuse/station.md)给每枚这样的胞的饱和荷至少 $c''/g_j$，与总荷上盖矛盾。

固定常数 $B\ge1$。在 $x\sim\mu/|\mu|$ 的抽样中，随 $J\to\infty$ 有概率趋一的事件，使宽 $r_J$ 且含 $x$ 的**任意**胞 $C$ 对所有充分大的 $n$ 都满足
$$
                \mu_n(C\setminus G_{n,J})\le C_A |C| .            \tag{6}
$$
这里 $|C|=r_J^3$，有限 $n$ 的起点允许依赖 $x,J$。事实上由 (5)，$\mu(B_r(x))/r^3\to\infty$ 在 $\mu$ 几乎处处。对 $i\ge J-10$ 且 $R_i> 16(B+1)r_J$ 的有限多个指标，$\mu(B_{R_i/2}^{\rm open}(x))> A R_i^3$ 同时成立的概率趋一。先固定 $J$ 再送 $n$，由开球下半连续传给 $\mu_n$。于是 $B_{(B+1)r_J}(x)$ 内所有点均不会因这些层号失败。余下的低密度点各有一个宽度至多 $O_B(r_J)$ 的中心球满足 $\mu_n(B_{R_i}(y))\le A R_i^3$。用[低密度覆盖](../diffuse/volume.md#一次覆盖全部低密度细胞)收下它们，得到 (6)，常数还可依赖 $B$。不对层号重复付费。

## 传至饱和胞的单侧比较

在 (4) 的包络下选[原质量比较 (1)](../packet/transfer.md)的 $\omega_i\downarrow0$，取 $\omega_i/\theta_i\to0$。对上述事件内的 $C$，设
$$
     M_C=\mu(C),\quad x_C=Q_X(\infty\mu|_C),\quad
     y_C=Q_Y(\mu|_C),\quad \widehat y_C=M_C/\sqrt{1+c(M_C/x_C)^2}.
$$
$c$ 为共同短距三次比，零质量略去。则对几乎每个平移及充分大的 $J$ 有
$$
   \boxed{\qquad
      (y_C-\widehat y_C)_+
         \le C_A |C|+ C_1\omega_J K_J M_C^3
             +o_J(1)\Delta_C\Theta^\chi_{>J}.
     \qquad}                                                        \tag{7}
$$
$\Delta_C$ 表删掉 $\mu|_C$ 的节省，最后的 $o_J(1)$ 统一于这些胞。此处估计的是 (6) 成立的胞，不对其它胞求和声称相同界。

取固定大 $s$，$c/s^2\le1/2$。先在 $\mu_n|_{C\cap G_{n,J}}$ 及其 $s$ 倍所成两表上使用[原质量比较](../packet/transfer.md)，(4) 由 $s\le1/t_n$ 及荷单调性保留。$Y$ 荷下盖由 (2) 及 GHS 保留。用[单胞有效质量 (3)](charge.md)，从好点移回整胞，$Y$ 荷最多增加 (6) 的质量，另一方面
$$
                (M,x)\longmapsto
            \frac{M}{\sqrt{1-c/s^2+c(M/x)^2}}
$$
对两自变量均非减。故右边除 $C_A|C|$ 外只须支付好点的后代三次量。对 $i>J$，任一宽 $r_i$ 的收费胞 $P$，只要 $P\cap C$ 带有好点质量，$\chi(D_i(\mu_n;o_P))=1$。因此该胞收费在删去整枚 $C$ 时，节省至少 $\kappa\theta_i g_i^2\mu_n(P\cap C\cap G_{n,J})^3$，这里用了删后密度因子不会增加。按同层相交计数，固定格后代的三次和至多为任意一套平移收费格同类和的固定倍。于是所需费用至多为
$$
       C_1\omega_J K_J\mu_n(C)^3
       +C_2\sup_{i>J}\frac{\omega_i}{\kappa\theta_i}
                      \Delta_C\Theta^\chi_{>J}(\mu_n) .
$$
现在先令 $n\to\infty$。只须传递整胞两表的固定剂量读数和 (1) 中的三次项，后者固定层用平滑核和几乎每份平移的零壁质量，细尾由三点能量尾紧。最后让 $s\to\infty$，得 (7)。不要求搬运随 $n$ 改变的好点集合本身。

**边界。** (7) 只付实际费用差。把它放回[原质量预留 (2)](../entropy/reserve.md)时，仍须分别核对 $S^\chi,\Theta^\chi$ 的新增密度槽在体位置的代价，不能直接用未截断稿的 (3)。
