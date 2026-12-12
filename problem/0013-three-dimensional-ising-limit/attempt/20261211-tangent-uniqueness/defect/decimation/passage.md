# 任意外侧和表下，穿过空环带传递两枚系数

采用[先平均标签](marginal.md)和[容量扩集](shield.md)的模型，固定整数 $k\ge1$。设 $S$ 上二点非对角行和上盖 $B$ 足够小。两层在 $i,ki$ 的和记为 $Z_i=\sigma_i+\tau_{ki}$。远端读数先取
$$
       O_y=\frac{\sigma_y}{G(0,y)}
                       -\lambda\frac{\tau_{ky}}{G(0,ky)},\qquad
                           0\le\lambda\le k^{-b},
$$
所有涉及 $O$ 的均值、协方差均指固定全部有限资料后将 $|y|\to\infty$ 的极限。$a,b$ 仍为滑动磁幂的下上指数。令
$$
    A_P(z)=\ell_X\left(\frac{\mathbf1_{\{Z_P=z\}}}{\Pr(Z_P=z)}\right),
       \qquad B_P(z)=\ell_Y\left(\frac{\mathbf1_{\{Z_P=z\}}}{\Pr(Z_P=z)}\right).
$$
$\ell_X,\ell_Y$ 取各自原格无穷远磁荷，先对另一层平均。由[有号投影](../../higher/signed.md)均有定义。

## 两种传递

取 $c\in P\subset S$，$P\subset Q_r(c)$，$r\ge1$。外侧 $E\subset S$ 离 $c$ 至少 $K r$，$K$ 大于固定常数。以下常数可依赖固定 $k$，与表长、图样概率和 $K$ 无关。任意指定 $Z_E=u$，记此条件下的运算为 $E_u,\operatorname{Cov}_u$。置
$$
       d_X=\operatorname{Cov}_u(O,\sigma_c),\qquad
       d_Y=-\operatorname{Cov}_u(O,\tau_{kc}).
$$
由给出和表后把第二层全体翻号，零标签把两枚自旋合为一枚，非零标签变成固定符号，两层的余图为带实场的铁磁图。因此 $d_X,d_Y\ge0$。还有
$$
          d_X\le 1+C B,\qquad
          d_Y\le \lambda+C k^{-2a} B ,                             \tag{1}
$$
此处 $C$ 可与 $k$ 无关。两项都无须典型性。

**改变内表。** 对 $D=\{i\in P:z_i\ne z_i'\}$，写 $\delta$ 表 $z'$ 的量减 $z$ 的量。给出内表 $Z_P$ 后的均值记为 $E_{u,z}$。则
$$
 \boxed{\quad
      \delta E_{u,z} O
          =d_X\delta A_P(z)-d_Y\delta B_P(z)
                                +O_k(K^{-\nu} C(D)).
 \quad}                                                             \tag{2}
$$
**内表再留一站。** 任取 $U\subset P$，$c'\in P\setminus U$，只给出 $Z_U=v$。记未指定外表时
$$
     a_U=\operatorname{Cov}_v(\ell_X,\sigma_{c'}),\qquad
     b_U=-\operatorname{Cov}_v(\ell_Y,\sigma_{c'}) .
$$
这里协方差中的 $\ell_X,\ell_Y$ 表各自层归一远站的极限。两者 $a_U,b_U$ 非负，且
$$
 \boxed{\quad
   \operatorname{Cov}_{u,v}(O,\sigma_{c'})
                   =d_X a_U+d_Y b_U+O_k(K^{-\nu}).
 \quad}                                                             \tag{3}
$$
$\nu>0$ 是模型常数。没有要求 $c'$ 离 $U$ 中的站远，也不在 (3) 的余项中支付这些站到 $c'$ 的最小距离。

## 全表后验的两项直接估计

给出 $Z_E=u$ 后，非零站两份已定，在零站令隐藏符号为第一层符号，另一份为其反号。先给出全部隐号。条件于这些符号，余下两层独立。$O$ 的条件均值每改一枚隐号，变化至多 $2+2\lambda$，由[硬翻上盖](flip.md)。$E[\sigma_c\mid\sigma_E]$ 的相应振幅至多 $2G(c,i)$，$E[\tau_{kc}\mid\tau_{kE}]$ 的振幅至多 $2G(kc,ki)$。在隐号表上，若 $f$ 单站振幅至多为一，$g$ 第 $i$ 站振幅至多为 $h_i$，则
$$
                 |\operatorname{Cov}(f,g)|\le C\sum_i h_i .        \tag{4}
$$
依次给出隐号并分解两份鞅差。每一步比较给正负后未给站的条件律，用[隐号稿 (4)](hidden.md)中的热浴及影响矩阵 $H$。由行列和小，$f$ 的差有常数上盖，$g$ 的差由 $\sum_j h_j \sum_{l\ge0}(H^l)_{ji}$ 上盖，再对 $i$ 求和。于是由全协方差、固定图样的层内条件二点上盖及 $G(kc,ki)\le C k^{-2a}G(c,i)$ 得 (1)。

另一方面，给定 $Z_U=v$ 后，第一层 $\ell_X$ 和 $\sigma_{c'}$ 对第一层隐号都是递增的，隐号有格条件。故
$$
       a_U\ge E\!\left[
           \lim_{|y|\to\infty}
          \frac{\operatorname{Cov}(\sigma_y,\sigma_{c'}
                                  \mid \sigma_U)}{G(0,y)}
                               \ \bigg|\ Z_U=v\right].             \tag{5}
$$
这里及 (3) 的正号都使用了第二层的翻号。

## 定倍壳上的两份小振幅

取足够大的固定 $D_0$，内壳 $\Sigma$ 是两层半径分别 $D_0r$ 和 $kD_0r$ 的盒面，中心分别为 $c,kc$，取整不影响证明。用 $E_\Sigma$ 表原格两份独立律给出该壳后的条件期望。设
$$
                W_v=\frac{\mathbf1_{\{Z_U=v\}}}{\Pr(Z_U=v)} .
$$
$U$ 可取 $P$。以下三界都是逐壳图样成立的，
$$
 \begin{aligned}
   \|E_\Sigma W_v\|_\infty&\le C,\\
   \|E_\Sigma(W_{v'}-W_v)\|_\infty
                &\le C_k\,g_r C(\{i:v'_i\ne v_i\}),\\
   \|E_\Sigma[(\sigma_{c'}-E_v\sigma_{c'})W_v]\|_\infty
                &\le C g_r\qquad(c'\notin U,\ c'\in P).
 \end{aligned}                                                      \tag{6}
$$

第一式由[相对混合](../../fk/mixing.md)。为证第二式，先只看一层的两份完整图样，设只在 $A$ 不同。将共同已知站固定，比较两份图样在内壳某张给值下相对原图样概率的密度比。其对数之差的绝对值至多为 $C g_{D_0r} C(A)$。确实，在所有壳图样下两份似然比的对数振幅由[任意实场交叉比 (3)](../../box/posterior.md)及格条件上盖于极端值的对数交叉比，归一化后对数范围包含零。对零场上盖将 $A$ 和壳各自接为一点，再按[完整环带 (3)](../../higher/corridor.md)上盖接线二点。$D_0$ 足够大可使二点不超过 $1/2$，故反双曲正切只付常数。细层用 $g_{kD_0r} C(kA)\le C_k g_r C(A)$。两份单层相对密度都有常数上盖，故其乘积的差至多 $C_k g_r C(A)$。再将 $W_{v'},W_v$ 的两份真实自旋图样按原格给定和表后的分配作[扩集耦合 (9)](shield.md)，两层全部改动集的期望容量至多为所改标签集容量的常数倍，证得第二式。

对第三式，$E_\Sigma W_v$ 已有上盖，只需比较给出和表后换两份壳时 $\sigma_{c'}$ 的条件均值。再给出全部隐号，在同一份完整图样下换壳，$c'$ 的均值差至多为 $C g_r$，由共同实场差及正臂上盖。同一隐号输入时，各隐号的单站条件正率随壳的变化也至多为 $C g_r$，因为两层单站条件均值各有此上盖，且有限能量给对数赔率局部 Lipschitz。壳固定时隐号影响矩阵仍由 $C[G(i,j)+G(ki,kj)]$ 上盖。故共同热浴下每站隐号错配概率至多 $C g_r$，再以 $c'$ 的二点行和支付这些错配，得第三式。这里即使 $c'$ 紧邻内侧任一给值也成立。

## 将定倍壳移到外侧

对只读 $P$ 的两层实函数 $F$，设原均值为零且 $\|E_\Sigma F\|_\infty\le m g_r$。其两层磁荷 $\ell_X(F),\ell_Y(F)$ 均由 $C_k m$ 上盖绝对值。确实先用 Markov 性把 $F$ 换成 $E_\Sigma F$，再用[有号磁投影 (1)](../../higher/signed.md)的磁荷界。下面有
$$
 \begin{aligned}
         |E_u F|&\le C_k m g_{K r},\\
  \operatorname{Cov}_u(O,F)
        &=d_X\ell_X(F)-d_Y\ell_Y(F)
                              +O_k(K^{-\nu}m).
 \end{aligned}                                                      \tag{7}
$$
第一式用两层分别的相对混合，取 $K$ 足够大。

第二式在半径 $K r/2$ 及其细层对应处取外壳 $\Theta$，先以 $E_\Sigma F$ 作内测试。给定外壳时，内核与原格两层独立的核一致。写 $m_X(\Theta),m_Y(\Theta)$ 为两中心站 $c,kc$ 的条件均值。函数
$$
       E[F\mid\Theta]-\ell_X(F)m_X(\Theta)-\ell_Y(F)m_Y(\Theta)
$$
在改变第一层外壳有序两张图样时，振幅至多为 $C_k K^{-\nu}m$ 乘 $m_X$ 的增量。用 t13v 的[有号边界相对翻转 (1)](../../../20261211-ising-kac-fold/extremal/order.md)，将另一层给出外壳后的条件平均先积入测试。该条件平均下的第一层磁荷与 $\ell_X(F)$ 的差至多为 $C_k K^{-a}m$，由第二层内壳边际密度的相对混合及第一层内壳磁荷的振幅上盖。交换层次同样成立，允许缩小 $\nu$。

在 $E_u$ 下第二层翻号，$O_y$ 对两层递增。把上式的余函数正负各加一次到 $C_k K^{-\nu}m(m_X-m_Y)$ 上，所得两函数均随外壳递增。由 FKG、两壳的 Markov 性及 (1)，其与 $O_y$ 的协方差给所需的双向余项上盖。送远得 (7)。

## 还原条件比值

给定 $Z_P=z$ 的 $W_z$，记 $p_z=E_u W_z$、$t_z=\operatorname{Cov}_u(O,W_z)$。由 (6)–(7)，
$$
 \begin{aligned}
   p_z&=1+O_k(K^{-a}),& |t_z|&\le C_k/g_r,\\
   |\delta p_z|&\le C_k g_{K r} C(D),&
   \delta t_z&=d_X\delta A_P-d_Y\delta B_P
                                      +O_k(K^{-\nu}C(D)).
 \end{aligned}
$$
由于 $E_{u,z}O-E_u O=t_z/p_z$，得到 (2)。对 $U\subset P$，令 $F=(\sigma_{c'}-E_v\sigma_{c'})W_v$。直接计算
$$
     \operatorname{Cov}_{u,v}(O,\sigma_{c'})
       =\frac{\operatorname{Cov}_u(O,F)}{p_v}
                         -\frac{E_u F}{p_v^2} t_v .
$$
用 (6) 第三式及 (7) 取 $m=C$，第二项至多为 $C_k K^{-a}$，首项中的两枚磁荷正是 $a_U,-b_U$，得到 (3)。
