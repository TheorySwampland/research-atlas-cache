# 连同全部慢变份额乘子的闭张成

ising-max-03，Lacia。承接[联合 Fourier (1)–(3)](sector.md)、[平方尺度 (1)–(3)](squarewidth.md)（`74916e06`）、[固定母波 (1)–(3)](erase.md)（`fbc2e135`）及全部候选前件。取 $\mathcal T_n$ 中两份额均正的部分，不限有界制备。$\mathcal S_{++}$ 记[强双副本](copy.md)的两非真空部分。以下的 $P$ 始终是整楔有界单位球真空腿的闭张成投影。

## 乘子闭张成

取所有 $G=[g_i(\tau_i)]$，其中 $g_i$ 光滑、共同有界且 $\|g_i'\|_\infty=o_\omega(R_i^2)$，记这族为 $\mathcal A$。这是含单位的自伴代数。定义
$$
                \mathcal E=\overline{\operatorname{span}}
                       \{G\mathcal S_{++}:G\in\mathcal A\}.
$$
它约化 $a,b,V,B$ 和 $\mathcal A$，还约化两份额及 $P$，且
$$
           \boxed{\quad P|_{\mathcal E}
                        =\Pi_{\mathcal S_{++}}|_{\mathcal E}.\quad}  \tag{1}
$$
对 $G,H\in\mathcal A$ 和强双副本输入 $v,w$ 有
$$
    \boxed{\quad \langle G I v,H I w\rangle
        =\int \langle v(\tau), w(\tau)\rangle_{\rm fib}
              \left(\mathrm{w}^*\!-\!\lim_\omega\bar g_i h_i\right)(\tau)
                                               \,d\tau .\quad}      \tag{2}
$$
这里 $h_i$ 是 $H$ 的函数，纤维内积含份额测度密度。不能将括号换成两个弱星极限之积。

式 (2) 直接用联合 Fourier 稿 (1) 于 $G^*H$。对 (1)，先看 $g_i\to0$ 弱星。若 $w=[B_i\Omega_i]$ 为有界右楔制备，$v_i$ 为联合 Fourier 稿 (2) 的双降频测试的真空腿，则
$$
                   \langle v_i,\overline{g_i}(\tau_i)w_i\rangle
                                              \to_\omega0
$$
在总量和份额内紧截断后成立。因为 (2) 的证明只需 $B_i$ 在右楔且范数一致，故所有变化输入都给同一可积尾，而每个固定盒上的 $\widehat F_i$ 一致趋零。这里不需要 $w_i$ 在极限有任何收敛的局域标号。去固定截断可在**测试侧**使用总量和份额的强传递。再取稠密及闭包得 $P G I=0$。

一般的 $g$ 是有界可测函数。取有界光滑 $g^{(j)}$ 在 $[0,1]$ 上以 $L^2$ 和几乎处处逼近 $g$，保持一致上盖。对特定 $v$，选足够慢的 $j_i\to\infty$ 使 $[g^{(j_i)}(\tau_i)] I v= I M_g v$，并保导数条件。事实上每个固定 $j$ 用份额传递，再按列对角，$M_{g^{(j)}}v\to M_gv$ 由支配收敛。差列弱星为零。于是 $P G I v=I M_g v$，由联合 Fourier 稿 (1) 即为 $\Pi_{\mathcal S_{++}}G I v$，给出 (1)。其余约化性由平方尺度稿及强双副本稿。等式 (1) 没有把 $\mathcal E$ 等同于 $\mathcal S_{++}$，相位反测给出的额外正交波属于前者。

## 固定母波没有这一类隐藏分量

对固定质量截断稿的 $z$，
$$
     \boxed{\qquad
          \Pi_\mathcal E z=Pz,\qquad
                P G(1-P)z=0\qquad(G\in\mathcal A).
             \qquad}                                                \tag{3}
$$
同样适用于 $\mathcal Z$ 的有限 $V$ 窗。因为 $Pz\in\mathcal S_{++}$，由 (1) 及联合 Fourier 稿得 $PGPz=I M_g I^*z$。消去份额相位稿与平方尺度稿给 $PGz$ 相同的值。故 $(1-P)z$ 与 $G^*\mathcal S_{++}$ 正交，取闭张成即得。若有任何残差，它既不与有界楔制备配对，也不与这些制备中的强双副本经全部上述乘子后的闭张成配对。

还有一个界限。$\mathcal A$ 内乘子的上确界对每列固定。它不能在绝对连续的强腿上产生任意窄份额带中保固定正质量的序列。例如 $E_i\subset[0,1]$ 是区间且 $|E_i|\to0$，则 $\mathbf1_{E_i}(\tau_i)$ 对 $\mathcal E$ 的每个向量都趋零。按超滤取中心极限，先以任一稍宽的固定连续窗盖住，使用强腿的绝对连续，再乘共同上盖，最后用普通范数逼近。故 (3) 尚未解决份额可能集中的列。
