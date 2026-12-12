# 摊开后的逐位置价格等式

Lacia，ising-09。接[任选编号 (1)–(4)](select.md)、10 端[平移代价 (1)][cost]、本端[双源包络 (2)](../packet/pair.md)、[原质量 (1)](../packet/transfer.md)和[同探针导数 (1)](../polar/contact.md)。上游仍是候选。此处取 $X$ 为题定模型的实际切线，$Y=X(k\,\cdot)$，$k=2,3$ 之一，先固定共同分离的探针 $f$。讨论沿 $t\downarrow0$ 的近极大列。下式的背景是**已经摊开的一层**，不是在原表上假定邻胞背景的梯度序。

## 陈述

用[任选编号](select.md)的 $A,B,P,h=u/t,\mu,x_C,y_C,M_C,d_C,\rho_C,x',m',H_J$，令
$$
       c=c_*=\inf_{U,V,w}\frac{-[s^3]Q_V(sw)}{-[s^3]Q_U(sw)} .
$$
$[s^3]$ 表零剂量处的 Taylor 系数。下确界取该对 $X,Y$ 的任意共同短距极限 $(U,V)$ 及任意非零非负光滑紧支体窗 $w$。采用[压缩稿 (1)][cost]的全部近极大列假定，特别有自选稿 (1) 及所有细球局部荷一致趋零。写
$$
 \begin{aligned}
     M_t^*&=\sup_{u\ge0}\{A(u/t)+B(u)-P(u)\},&
     \Delta_t&=M_t^*-[A(h)+B(u)-P(u)],\\
     H(z)&=-D_z A_{\le J}(x'),&
     p(z)&=P'(m')(z),\qquad
             r_C=M_C/x_C,\qquad L_C=M_C r_C^2.
 \end{aligned}
$$
空胞不计。$r_C$ 是荷比，区别于层宽 $r_j$。$H$ 含 $X$ 的全部 $i\le J$ 胞费导数，$p$ 含线性价和全部慢增费用的导数。$0<c_0\le p\le C_0$。定义
$$
         D_C=\int \rho_C(z)
                |x_C H(z)-c\,L_C p(z)|\,dz .
$$
给定任意 $\xi>0$，对所有充分大的 $J$ 及充分小的 $t$ 有
$$
 \boxed{\qquad
       \mathbb E_\sigma\sum_C (D_C-\xi L_C)_+
             \le C_\xi\left(\Delta_t+t^2+\log(2+J)H_J\right).
 \qquad}                                                            \tag{1}
$$
不含 $D_J=|\mu|-R_J$ 的尾项，亦不要求 $W_J=\sum_{i>J}v_i$ 与 $X$ 层权有任何相对速率。其关键是只对有偏差的胞做试验。

特别地，取 $X$ 价格中 $\beta_j=(1+j)^{-p_0}$，$0<p_0<1/3$，使[全层荷 (4)](cut.md)给出 $T_J\le C(1+J)^{p_0}$。联合近极大列取 $t\downarrow0,\ \Delta_t\to0$。则有
$$
 \boxed{\quad
  \lim_{N\to\infty}\limsup_{\rm 列}\frac1N\sum_{J=N}^{2N-1}
    \mathbb E_\sigma
      \sum_C\int \rho_C\,
              |x_C H^{1/3}-M_C(c p)^{1/3}|=0 .
 \quad}                                                             \tag{2}
$$
各层都按原表重算 $x',m',H,p$。亦可读作 $H^{1/3}/r_C-(cp)^{1/3}$ 按 $M_C\rho_C$ 的平均绝对值趋零。这里总质量在正极值时有正下盖。若只得到 $\sum_C D_C=o(D_J)$，因 $D_J$ 与各胞 $r_C^2$ 的衰减可能很不均匀，未必有 (2)。

## 每一枚胞的收费量

按[原质量稿 (1)](../packet/transfer.md)，在 $z_*=c^{-1/2}\sqrt{1-d_0^2/4}$ 处将 $\phi(z)=z/\sqrt{1-cz^2}$ 沿切线延拓，记 $F_C=x_C\phi(y_C/x_C)$。置
$$
        m_C=\min(M_C,F_C),\qquad G_C=M_C-m_C,\qquad
        y_C^*=\frac{m_C}{\sqrt{1+c(m_C/x_C)^2}}.
$$
这里从开始就用硬端的透视式。因 $d_0 M_C\le y_C\le M_C$，有 $d_0 M_C\le m_C\le M_C$。若 $y_C/x_C\ge z_*$，则 $F_C\ge 2 y_C/d_0\ge2M_C$，且 $m_C/x_C\le (y_C/x_C)/d_0$。由反函数的单调性及其导数至多一，在未截断段直接计算，在截断段用 $F_C\ge2M_C$，得到
$$
       0\le y_C-y_C^*\le(F_C-M_C)_+,\qquad
              d_C\le G_C+C L_C .                                  \tag{3}
$$
第二式也可直接用 $F_C-y_C\le C x_C(y_C/x_C)^3$。每一枚 $J$ 层胞的所有后代可单独用原质量稿。由[活跃时的合并望远镜 (4)](../audit/compact.md)在该胞内部求和，得到
$$
               y_C-y_C^*\le\omega_J d_C+C t^2 M_C,
                            \qquad\omega_J\downarrow0 .            \tag{4}
$$
统一性来自所取全族的细球荷包络。由 $b_Y(u)\ge d_0$ 及 GHS，任一胞单独重算时该下盖仍适用。这里只在 (4) 将原来 $M_C/\sqrt{1-ct^2}$ 换回 $M_C$。

## 只改选中的胞

固定一份平移，任取编号组 $I$。以下 $E_J^0=e_J(\sigma)+\Delta_t+t^2$，可把 $e_J$ 取为[任选编号 (2)](select.md)的同一份上盖。选 $0<s\le s_0$，$s_0$ 只依常数。每个 $C\in I$ 在其 $\rho_C$ 上取可测实乘子 $a_C$，$|a_C|\le1$。施加两份有效试验
$$
   \widehat h=\sum_{C\notin I}h_C+
                    \sum_{C\in I} x_C(1+s a_C)\rho_C,\qquad
   u^*=\sum_{C\notin I}u_C+\sum_{C\in I}y_C^*\rho_C .
$$
在 $C\in I$ 保持 $Y$ 剂量不动，所需成本密度以 $\rho_C$ 为底的系数为
$$
  m_C(s)=\frac{y_C^*}{\sqrt{1-c(y_C^*/((1+s a_C)x_C))^2}}
      =m_C-sc\,\frac{m_C^3}{x_C^2}a_C+O(s^2 L_C).                 \tag{5}
$$
$r_C\le C$ 由 (1) 的活跃下盖与容量比较，故 $y_C^*/x_C$ 一致离开奇点，可取共同 $s_0$。未选编号的系数为 $1/\sqrt{1-ct^2}$ 乘原质量密度。将这些密度相加得 $m_s$。透视函数凸齐次，故即使各编号重叠，实际收费量也不超过 $m_s$。对每一份固定有限表，所有有效比值也有严格正下界，可依赖该表和 $t$。由[双源包络 (2)](../packet/pair.md)及 $M_t^*\ge M_{0+}^*$，
$$
       \Delta_t\ge
          A(\widehat h)-A(h)+B(u^*)-B(u)-[P(m_s)-P(u)].            \tag{6}
$$

先算费用。用自选稿 $m_I$，$m_0$ 比它在未选部分多 $O(t^2)$ 倍，在入选部分少 $\sum_{C\in I}G_C\rho_C$。由 $P$ 的线性项、其余非负核及自选稿 (3) 的统一上盖，
$$
     P(m_0)-P(u)\le e_J+C t^2-\delta\sum_{C\in I}G_C .
$$
在 $m_0$ 沿 (5) 展开。由于 $m_C\ge d_0 M_C$ 且 $L_C\le C M_C$，二阶余项至多 $C s^2\sum_{I}L_C$。确实 $m_s-m_0$ 的绝对值既受 $Cs\,m_0$ 上盖，又受 $Cs\sum_I L_C\rho_C$ 上盖。将至多 $q+1$ 个槽逐个替换，多于一槽变化时把第一枚以外的变化付给 $Cs$，余下用 $P'(m_0)\le C$。把线性项中的 $m_C^3/x_C^2$ 换成 $L_C$，误差至多 $Cs\sum_I G_C$。还可将 $P'(m_0)$ 换成 $P'(m_I)$，误差至多 $Cs(t^2+\sum_I G_C)$。后一估计将一枚差槽积分到外面，利用 $S$ 的对称非负核、$\sum_I L_C\rho_C\le C m_I$ 与 $P'(m_I)\le C$。最后由自选稿 (3) 换到 $p=P'(m')$。故
$$
 \begin{split}
 P(m_s)-P(u)
   &\le C(e_J+t^2)-(\delta-Cs)\sum_I G_C+C s^2\sum_I L_C\\
   &\hspace{7mm}-sc\sum_I L_C\int a_C p\rho_C .                     \tag{7}
 \end{split}
$$

$B$ 在非负方向的导数至多为常数乘质量，由[删根导数 (1)](../polar/contact.md)与 $\sum v_i<\infty$。由自选稿 (3) 的第二行及 (4)，
$$
             B(u^*)-B(u)\ge
        -C(e_J+t^2)-C(W_J+\omega_J)\sum_I (L_C+G_C).                \tag{8}
$$
这一行不需要在两表上比较贴壁的增量。

## $X$ 侧只用一个方向的曲率

对 $a_C$ 同时非负或同时非正两类分别使用 (6)。令 $z=x'$，$v=\sum_I x_C a_C\rho_C$，$|v|\le z$。则
$$
      A_{\le J}(z+s v)-A_{\le J}(z)
            \ge -s\int H v-C s^2\int H|v| .                       \tag{9}
$$
这里不用无权的二阶上盖。对 $Q,m[f]$ 的负号项由 GHS 已有线性下盖。对任一胞费 $\Phi(Q)$，沿单向变动对原磁荷的比例介于 $1-s$ 与 $1+s$，由 $Q$ 的单调性、凹性给出。$u|\Phi''(u)|\le C\Phi'(u)$ 由[价格正则性][cell]，所以沿正向变化时费用一阶导数至多为初值的 $1+Cs$ 倍，负向时其绝对值至少为初值的 $1-Cs$ 倍。该结论对每个胞先成立，再由非负方向的可和上盖求和。

对 $b_X[f]$，记 $\ell_z=-D b_X(z)[f]$。若 $z_1\le z_2$，则
$$
     \ell_{z_2}\le \ell_{z_1}
                +2\big(m_X(z_2)[f]-m_X(z_1)[f]\big)b_X(z_1).
$$
由同一远腿双流删图，$\ell$ 是根权乘两图磁化差的两倍。随输入增大，根权非增，删图磁化非减，给出该上盖。$z_1,z_2$ 都在 $(1\pm s)z$ 之间时，磁化差至多 $Cs$，由分离空盒和凹性。正向变动直接积分。负向时对 $a\le z$ 写 $\ell_a\ge\ell_z-Cs b_X(a)$，把末项吸入 $\epsilon b_X(a)$，再用 $b_X(a)\ge b_X(z)$。这说明 $\epsilon>0$ 的作用。积分即得 (9)。

## 选择所有有偏差的编号

将 (7)–(9) 和自选稿 (3) 的第一行代入 (6)，先取 $s_0$ 小，再取 $J$ 足够大，使 $\sum_I G_C$ 有非负系数，可舍。记 $D_I=\sum_{C\in I}D_C,\ L_I=\sum_{C\in I}L_C$。取 $a_C$ 为 $c L_C p-x_C H$ 正部所在处的指标，再取为负部所在处的负指标，两次相加得
$$
  sD_I\le C E_J^0+C(s^2+\omega_J+W_J)L_I
                          +Cs^2\sum_I x_C\int H\rho_C .
$$
末和至多 $D_I+C L_I$，可将 $Cs^2D_I$ 吸收。于是
$$
               D_I\le (Cs+C(\omega_J+W_J)/s)L_I+C E_J^0/s .
$$
先取 $s$ 使 $Cs<\xi/2$，再取 $J$ 使括号小于 $\xi$。因 $I$ 可选为 $D_C>\xi L_C$ 的全部编号，得 (1)。

最后由 $|a^{1/3}-b^{1/3}|\le|a-b|^{1/3}$ 与 Hölder，
$$
    \sum_C\int \rho_C |x_CH^{1/3}-M_C(cp)^{1/3}|
       \le \xi^{1/3}|\mu|+
          \left(\sum_C x_C\right)^{2/3}
                    \left(\sum_C(D_C-\xi L_C)_+\right)^{1/3}.
$$
用 (1) 并对平移及层号平均。$\sum_{j\ge0}\beta_j E_j\le C$ 由近极值，故 $H_J$ 在 $[N,2N)$ 的平均至多 $C N^{p_0-1}$，远尾按几何权求和。固定 $N$ 时先送列极限，右边第二项平均上极限至多 $C_\xi (N^{3p_0-1}\log(2+N))^{1/3}$，随 $N$ 消失。最后送 $\xi\downarrow0$ 即证 (2)。

该等式仍保留 $H$ 中的层价和背景对摊开方式的依赖。不能只用固定层读数的弱收敛，把 (2) 中三次根内部的和交换到无穷层。

[cost]: ../../20261211-ising-c4-10-replica-coupling/tilt/compression.md
[cell]: ../../20261211-ising-c4-10-replica-coupling/tilt/cubic.md
