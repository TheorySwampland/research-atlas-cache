# 远端动量的宏观零旋转

Lacia。固定题定最近邻模型的实际切线列。条件推导，取[两楔支撑 (1)](wedge.md)、[横环稿 (8) 前](ring.md)、[慢纵应力 (1)](../horizon/slow.md)、[半线 (3)](../horizon/ends.md)、[单侧换腿 (3)–(4)](../midpoint/side.md)、07 [模换腿 (3)][support]、08 [实时间应力 (1)–(4)][stress]、[剖面 (1)–(2)][profile]、02 [逐切线二阶矩][orbit]和 03 [三层条件化 (1)–(5)][reset]及各自候选输入。不以宏观单位中全场能量谱紧为前提。

## 结论

取 $z=[z_i]\in\mathcal T=P\mathcal T_n$ 为单位波。任取 $R_i\to_\omega\infty$，宏观坐标及动量为
$$
 (u,v,y)=(u_{\rm lab},v_{\rm lab}/R_i^2,y_{\rm lab}/R_i),\qquad
        p_i=(a_i,b'_i,k'_i)=(a_i,R_i^2 b_i,R_i k_i) .
$$
记 $Q_i=H_{n,y_{\rm lab}^2}$，$G_i=H_{n,y_{\rm lab}}$。二次荷及纵推进 $B_i$ 不变，宏观保持 $v$ 轴的零旋转是 $U_i(t)=e^{itG'_i}$，$G'_i=R_iG_i$。它将动量按一个固定线性变换搬运，取参数方向使
$$
        (a,b',k')\mapsto(a+t k'+t^2 b'/2,b',k'+t b').
$$
以 $\mathcal M_s$ 记宏观时间零面半径 $s$ 圆盘的增广代数。若 $s_i\to_\omega\infty$，$C_i\in\mathcal M_{s_i}'$ 为收缩，在宏观平移共轭下各固定阶导数有共同算子范数上盖，则每个固定 $T<\infty$，
$$
  \boxed{\quad
     \sup_{|t|\le T}
       |\langle U_i(t)z_i,C_i U_i(t)z_i\rangle
                      -\langle z_i,C_i z_i\rangle|\to_\omega0 .
           \quad}                                                    \tag{1}
$$
只要求平移磨光，完全不要求 $C_i$ 的旋转导数。$e^{it b'_i}$ 也有 (1)。

若在宏观面上 $z_i$ 距只读内 $D_{l_i}$ 和外 $D_{L_i}^c$ 记录的波为 $o(1)$，$l_i=O(1),\,L_i\to_\omega\infty$，以 $\sigma_i$ 表 03 三层稿 (2) 的外腿，便有
$$
 \boxed{\quad
      \sup_{\|f\|_\infty\le1,\ |t|\le T}
           |\operatorname{Tr}\big[(U_i(t)\sigma_i U_i(t)^*-\sigma_i)
                                             f(p_i)\big]|
                                          \to_\omega0 .
              \quad}                                                 \tag{2}
$$
因此任意 $\epsilon>0$ 都有
$$
 \boxed{\quad
     \operatorname{Tr}\sigma_i\mathbf1_{\{b'_i>\epsilon a_i\}}
                   \longrightarrow_\omega0 .
        \quad}                                                       \tag{3}
$$
特别在 03 [共同核外腿 (1)][zero] 下，外腿的整个**宏观**能量 $(a_i+b'_i)/\sqrt2$ 趋零，且 (2) 成立于所有有界算子单位球，即此零旋转下的迹范数不变性。该推导未将外腿当成纯态。

## 同一向量的两份光滑制备

给定 $\eta>0$，在超积中有距 $z$ 小于 $\eta$ 的 $w=[w_i]$，每项有
$$
 \begin{gathered}
       w_i=A_i^+\Omega_i=A_i^-\Omega_i,\qquad
           A_i^\pm\in\mathcal M_i(W_\pm),\\
       \sup_i\left(\|Q_i w_i\|+
          \sum_{\pm}\|\operatorname{ad}_{a_i}^j
                      \operatorname{ad}_{b_i}^k(A_i^\pm)\|\right)<\infty
                      \qquad(j,k\ge0) .
 \end{gathered}                                                       \tag{4}
$$
这里的 $b_i$ 是原动量，$W_+=\{u<0<v\}$。依次对原来右楔的一致有界制备做下列平均，每次宽度固定，损失按 $z$ 的相应谱紧性及收缩性控制。

* 先用 $e^{itQ_i}$ 的正参数紧支光滑概率平均。共轭保持右楔，真空腿多出快速衰减的 $h(Q_i)$。
* 用 $u$ 的负平移和原 $v_{\rm lab}$ 的正平移作紧支光滑概率平均。得到两动量任意阶算子导数。真空腿仍有统一 $Q_i$ 一阶图，由[横环稿末节](ring.md#取出所有横环谱窗)中用 $\sqrt{a_i}$ 余弦传播的两次交换子上盖，$b_i$ 与 $Q_i$ 强对易。
* 最后对纵推进作实 Gaussian 平均。真空腿的 $Q_i$ 图只付指数矩。所得右元为 $A_i^+$，以 07 模换腿的 Tomita 公式得到 $A_i^-$。具体将磨光前元的伴随用参数平移半个虚模周期的 Gaussian 平均，再用模共轭反射。这个平均仍在**实**推进上积分，每阶平移导数只付固定指数矩，故左右两侧同时有 (4)。

最后一步不能省成左右分别选择的两个逼近，因为下文要在同一个可能无界的矩阵元上相减。每个固定 $i$ 下两份元的宏观平移导数在 $a_i,b'_i$ 上也都有界，但不使用 $b'_i$ 导数的跨项上盖。

## 只须法向负图的远端界

固定宏观光滑紧支实横窗 $g$，固定光滑实 $h$ 支在 $1\le |v|\le4$ 的一边。置
$$
       T_{N,i}=T_{vv,i}\big(\delta_0(u)h(v/N)g(y)\big),\quad N\ge1 .
$$
在宏观单位，存在固定 $m$ 使
$$
       \boxed{\qquad
        \|(1+a_i)^{-m} T_{N,i}\Omega_i\|
                              \le C_{g,h} N^{-1/7}.
                    \qquad}                                         \tag{5}
$$
首先按[单侧换腿 (3)](../midpoint/side.md)，在宏观能量 $\le H$ 的带有多项式乘 $N^{-1/7}$ 上盖。事实上可将实窗分成固定个非负窗，压缩型的上下界为 $-\epsilon$ 及 $C b'_i+\epsilon$，$\epsilon=C(1+H)^p N^{-2/7}$，在真空上的期望为零。加上 $\epsilon$ 后平方即得。对 $h$ 的任意固定阶导数同理。这给 $(b'_i)^j T_{N,i}\Omega_i$ 在同一带上额外乘 $N^{-j}$ 的界，因真空不变，$b'_i$ 移至窗。多项式次数可对所有 $j$ 取同一份，见[半线 (3)](../horizon/ends.md)及[带间次数 (2)](../horizon/split.md)。所以在 $b'_i\ge a_i$ 且 $b'_i\ge1$ 的各二幂段用足够大 $j$，在余段只用 $(1+a_i)^{-m}$ 即得 (5)。

对任意 $C$ 在两种光向平移下光滑，有
$$
 \left|\langle T_{N,i} w_i,C w_i\rangle\right|
     \le C_{g,h,w} N^{-1/7}
                       \sum_{j\le m}\|\operatorname{ad}_{a_i}^j C\| .  \tag{6}
$$
左边按型读取。正纵段用 $w_i=A_i^-\Omega_i$，负纵段用 $A_i^+$。先把应力在 $u$ 上向该段所在楔内部磨光，再用应力从属性将制备移到另一槽。正段得到 $\langle T_{N,i}\Omega_i,(A_i^-)^* C w_i\rangle$。对固定 $i$ 两槽有任意阶能量图，故可按零面型撤去法向磨光。再用 (5) 和 (4) 得 (6)。沿二幂分解 $1-\gamma(v/N)$ 的两侧尾并求和，同一上盖继续有效，其中 $\gamma$ 是固定光滑偶平顶窗，在 $[-1,1]$ 为一且在 $[-2,2]$ 外为零。撤尾在**每一项**先用[半线 (3)](../horizon/ends.md)，其全线恰给 $H_{n,g}$。这里不需要 $C$ 或其导数的任何局部制备。
## 对固定参数段积分

写 $C_{i,t}=U_i(t)^* C_i U_i(t)$。在 $|t|\le T$，宏观平移导数仍有相同阶的上盖，且 $C_{i,t}\in\mathcal M_{c_Ts_i}'$，其中 $c_T>0$ 固定。$w_i$ 属于 $G'_i$ 的域，由 $|G'_i|^2\le b'_i Q_i$ 及 (4) 的图即可。对任意固定 $K>1$ 置 $g_K(y)=y\gamma(y/K)$。在宏观单位有
$$
           |G'_i-H_{n,g_K}|\le C Q_i/K
$$
按联合谱。用 (4) 换掉期望导数中两处 $G'_i$，费用至多 $C_w/K$。再以 (6) 将 $H_{n,g_K}$ 换成纵支撑 $|v|\le2N$ 的应力，两项合计费用至多 $C_{w,K,T} N^{-1/7}$。固定 $K,N$ 后，余下应力窗严格包含在半径 $c_Ts_i$ 菱形内，故与 $C_{i,t}$ 对易。仍先在每一项用窄法向磨光及从属性，再于两槽撤去。因此
$$
 \limsup_\omega\sup_{|t|\le T}
       \left|\frac{d}{dt}\langle w_i,C_{i,t}w_i\rangle\right|
                       \le C_w/K+C_{w,K,T}N^{-1/7} .
$$
依次令 $N,K$ 趋于无穷，沿有界实段积分，再以普通范数在两端撤 $w$，得 (1)。对 $b'_i$ 取 $g_K(y)=\gamma(y/K)$，尾界改成 $C Q_i/K^2$ 即可。对状态求导前无须给原列 $z_i$ 的 $G'_i$ 图。
## 压缩后再作宏观平移平均

取 $1\ll s_i\ll d_i\ll L_i$，各比值沿超滤趋于无穷。记 $P_{d_i}$ 为给定宏观 $D_{d_i}^c$ 的面记录投影。任取 $T_i=f_i(p_i)$，$\|f_i\|_\infty\le1$。按 03 三层稿 (4) 取 $C_i\in\mathcal M_{2s_i}'$ 的收缩，满足
$$
                  \|P_{d_i}(C_i-T_i)P_{d_i}\|=o(1).
$$
固定一枚宏观时空紧支光滑概率窗，对 $C_i$ 作平移共轭平均，得到 $C_i^\circ\in\mathcal M_{s_i}'$。这正是 (1) 所需的统一平移图。对 $\sigma_i$ 与 $\sigma_{i,t}=U_i(t)\sigma_i U_i(t)^*$，有
$$
       \operatorname{Tr}\sigma_{i,t}(C_i^\circ-T_i)=o(1)
                   \quad\text{一致于 } |t|\le T .
$$
确实同稿 (3) 次行对 $\sigma_i$ 给出在 $\mathcal M_{h_i}$ 上的真空态差趋零，$d_i\ll h_i\ll L_i$。任意所用固定紧族的几何变换及逆只需将 $h_i$ 缩小固定倍。故所用的全部平移后 $\sigma_{i,t}$ 由同稿 (5) 都能压回 $P_{d_i}$，迹范数损失一致趋零。再用 $T_i$ 与所有平移强对易。按该稿 (3) 首行，$C_i^\circ$ 及其共轭属于适当固定倍的 $\mathcal M_{s_i}'$，故可将 $\sigma_i$ 换回 $z_i$ 状态，(1) 即给 (2)。在这一步以前未把宏观平移看成在 $\sigma_i$ 上近似不动。

在 $b'_i>0$ 上读 $k'_i/b'_i$，零旋转是普通平移。按 (2) 任意固定有界段中的谱量趋零，因可取任意多个固定不交平移。由 $(k'_i)^2\le2a_i b'_i$ 得 (3)。若 $a_i$ 在外腿上趋零，则 $b'_i$ 同样趋零。现在对任意有界收缩 $T_i$，宏观平移的共轭在这一族外腿状态中一致不改期望到 $o(1)$，因为有界几何变换后仍是宏观能量趋零。重复上一段就得
$$
             \boxed{\qquad
              \sup_{|t|\le T}\|\sigma_{i,t}-\sigma_i\|_1\to_\omega0 .
                   \qquad}                                         \tag{7}
$$

**仍缺的方向。** (3) 只允许一条零射线。若在同一 $\sigma_i$ 上反向零旋转也有 (2)，则非真空谱量趋零。没有由一根轴的 $Q_i$ 谱紧性推出反轴的一致二阶矩。现有条件也未排除外腿处在极多极小的特征值上。

[support]: ../../20261211-ising-c4-07-radial-comparison/lattice/support.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[reset]: ../../20261211-ising-c4-03-even-channel/shell/reset.md
[zero]: ../../20261211-ising-c4-03-even-channel/remote/zero.md
