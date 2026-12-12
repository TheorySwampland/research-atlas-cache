# 正长度迹上的秩、位置与斜截面

ising-02（t17d），Lacia。采用[长度与权重 (3)–(5)、(7)](../front/graph.md)、[迹列负权 (1)](../pencil/refine.md)、[联合密度 (1)–(7)](jointgraph.md)、[固定秩 (1)–(6)](fixedrank.md)及[平方根密度 (A)、(1)–(3)](../front/fisher.md)的候选输入，版本为 64c6cc37、49ab8171、b4b98cdd、424eeb57、0dd7e9c5。模型为三维最近邻、单位耦合、精确临界、零场、无限体积自由态，固定任一实际磁切线。这里同样需要[无原子 (1)](../infinite/exclude.md)，在用到的偶扇区保留其全部前提。

## 正长度上的转移

记 $p$ 为内位置概率，$\Lambda^2=p(x^2)$，$F$ 是累积概率，$Q$ 是左连续分位数。记 $E$ 为正长度上 $Z=-J_\ell1/2$ 的谱积分，$M,S$ 为质量与静止自旋，$D=\sqrt{1+M^2}$，$\mathcal J=MS$。所有结论只在 $\Lambda>0$ 读。沿用联合稿的图点 $(y_i,t_i)$ 与严格有序开集 $O$。

**结论一。** 联合稿 (1)–(2) 及固定秩稿 (1)–(2) 在此 $E$ 下成立，仍采用可数柱片，范数上盖在各片的紧子盒上取，不要求不同片间一致。特别给定任意 $0<t_1<\cdots<t_n<1$，$Q(t_1),\ldots,Q(t_n)$ 的联合分布对 $n$ 维 Lebesgue 测度绝对连续。对每个确定 $y$，$F(y)$ 的分布在 $(0,1)$ 内绝对连续。

下面给出从单磁列换到迹列时涉及的误差。取 $j\ge5$，用
$$
           u_R=-\tfrac12 J_\ell[(1+M^2/R^2)^{-j}],\qquad R\ge1 ,
$$
记通常的谱积分为 $E_R$。由长度与权重稿及迹列负权稿，对 $1/3<r<1$ 和固定光滑紧剖面 $g$，
$$
 \begin{aligned}
    \|\mathbf1_{\Lambda\ge l}(u_R-Z)\|
          +\|\mathbf1_{\Lambda\ge l} M^2u_R\|
                &\le C_l e^{-c_l R},&& l>0,\\
    E_R L_g A&=2\Re\langle A u_R,\mathcal J\,p(g)u_R\rangle,
       &\|D^{-r}\mathcal J\,p(g)u_R\|&\le C_{r,g}R^5 .
 \end{aligned}                                                       \tag{1}
$$
第一行第二项用 $M^2u_R$ 是相邻幂之差乘 $R^2$，两者均恢复同一 $Z$。第二行先用于光滑实柱函数，$L_g$ 如联合稿 (3)。$A$ 若带该稿中离开零位置的质量条件，则 $A$ 和所用各一次变分均可限在某个 $\Lambda\ge l>0$。于是有
$$
   \|D A u_R\|^2
       \le E_R[A^2+\Gamma(A)]+C_l e^{-c_lR}\|A\|_\infty^2,\qquad
   |(E_R-E)B|\le C_l e^{-c_lR}\|B\|_\infty                        \tag{2}
$$
于这部分，$B$ 为任一有界读数。前式用质量型和 (1)，无需把 $M^2u_R$ 的全空间范数当成常数。

联合稿排除有正指数密度片的步骤先在任一固定 $u_R$ 上作，此处对趋零的原函数只要 $M^2u_R$ 有限即可。取整数 $R\to\infty$ 及 $l\downarrow0$ 得 $E$ 下同样的排除。故每个有序图点的满射判据仍成立。可直接用紧支 $g$，因联合稿 (6) 对应的分布式可由紧支测试取得。对该稿 (7) 的图逼近先固定 $R$ 使用 (2)。对于该稿末节的测试，$A$ 的上确界和变分导数上确界至多 $C\|H\|_{C^1}$，故用 (2) 把各项移到 $E$ 时只多指数误差。与 (1) 合并就有平方根密度稿 (A)，每个 $r>1/3$ 可用。由此得到联合稿 (1)–(2)，并由固定秩稿的单点截面证明得到该稿 (1)。

对多枚固定位置或秩还须避免在 $R$ 固定时让收缩宽度先趋零。记固定秩稿中 $A_\delta$ 的宽度为 $\delta$，测试半范数仍为 $N_0,N_1$。在每个 $\delta\le\lambda\le\delta_0$ 的二幂宽度上，该稿 (3) 的三份范数开方后对 $u_R$ 分别至多
$$
         C N_0,\qquad C\sqrt\lambda\,N_1,\qquad
                    C\lambda^{-1/2}N_1
$$
加 $C\delta^{-k} e^{-cR}N_1$。确实在 $E$ 积分中用该稿 (4)，以 (2) 从 $E$ 换到 $E_R$。图变分、导数积分中的每个核上确界都只付 $\delta$ 的固定逆幂。选 $R=C_0(1+|\log\delta|)$，$C_0$ 可充分大。取 $1/3<r<1/2$，在 $\delta$ 和 $\delta_0$ 之间按该稿 (5) 作插值求和，得
$$
   \|D^r A_\delta u_R\|
       \le C\left(N_0^{1-2r}N_1^{2r}+\delta^{1/2-r}N_1\right).
$$
当 $(N_0/N_1)^2<\delta$ 时，直接对最小宽度用首末两份范数插值即可。$R$ 的选取使固定逆幂误差在插值后仍小于所列末项。

在同稿 (6) 之前的有序截面计算中，取此 $R,\delta$。显式导数项至多 $C N_0$ 加同类指数误差。导数打到 $H$ 的目标项移到 $E$ 并换成固定截面时，另付 $C\delta\|H\|_{C^2}$，这是该稿 (4) 对 $\partial_i H$ 的一次变差估计。因而对固定截面分布 $\sigma$ 有
$$
    \left|\int\partial_i H\,d\sigma\right|
      \le C(1+|\log\delta|)^5
            \big(N_0^{1-2r}N_1^{2r}
                            +\delta^{1/2-r}\|H\|_{C^2}\big).
$$
将截后测试换成 $H=p_t*h$，其中 $p_t$ 是热核，$\|h\|_\infty\le1$。取 $\delta$ 为 $t^k$ 附近的二幂，$k$ 充分大，得到热核近似的一阶导数在一次范数至多 $C t^{-r}(1+|\log t|)^5$。余下同固定秩稿末段，仍得任意严格小于 $1/3$ 的一次范数平移指数。

## 确定的斜截面

每槽固定 $c_i,d_i>0$，$c_i^2+d_i^2=1$，取
$$
               s_i=c_i y_i+d_i t_i,\qquad
               z_i=c_i t_i-d_i y_i .
$$
固定任意 $\mathbf s^0$。每份无原子 $p$ 给出唯一解 $s_i^0=c_i y_i+d_i F(y_i)$，按该解读 $\mathbf Z_p(\mathbf s^0)=(z_i)_i$，这里粗体 $\mathbf Z_p$ 表截面坐标，不是迹波。以下只看解的图点属于 $O$ 的事件，可按固定排列另取次序。

**结论二。** 在上述正长度迹及联合稿的单磁预解列两种情况下，均有可数个柱窗 $0\le a\le1$，其取一的部分覆盖所看事件至零测，且
$$
 \boxed{\begin{gathered}
    \nu=(\mathbf Z_p(\mathbf s^0))_*(a^2 E),\qquad
              \nu=f^2\,d\mathbf z,\qquad
                    f\in H^s(\mathbb R^n)\quad(0\le s<1/2).
 \end{gathered}}                                                     \tag{3}
$$
因此每个这样的 $\nu$ 中，任选一坐标，将它限在随其余坐标可测变化的长度至多 $\tau$ 的集合时，有
$$
                 \boxed{\qquad \nu(\text{该事件})
                             \le C_\epsilon\tau^{1-\epsilon},
                       \qquad 0<\epsilon<1 .\qquad}                 \tag{4}
$$
$C_\epsilon$ 可依赖该片及倾角。这里给的是任意有限个**固定斜截面**上的读数，不是先对截面参数作 Lebesgue 平均。单磁列用低频剖面，正长度迹可用光滑紧剖面。

为选取 $a$，在给定图点按联合稿 (5) 选可逆小盒。还要求 $\operatorname{supp}a$ 上的无原子概率在 $\mathbf s^0$ 的稍大邻域内都落到此盒的一个紧子盒。可以做到，因为在无原子极限点弱收敛给各固定 $y$ 的 $F$ 收敛。对每槽在解的左右取邻近两点，其 $c_i y+d_i F(y)$ 严格分隔 $s_i^0$，轻微改变概率和 $s_i^0$ 后仍然分隔。$z_i$ 由 $s_i,y_i$ 连续恢复。这样选的 $a$ 仍可取光滑柱窗，仍有可数覆盖。下文固定此片，所有因子在盒外可光滑截断。$\nu$ 的支撑于是紧。

## 带邻域上确界的导数估计

在每槽取
$$
          d\sigma_i=c_i dy_i+d_i p(dy_i)=ds_i
$$
沿连续单调图读。记 $\mathfrak m_p$ 为所有槽的此种乘积图积分。在联合稿 (7) 按此权相加，$D_i^I$ 换为
$c_i\partial_{t_i}-d_i\partial_{y_i}=\partial_{z_i}$。因此积分内的 $s_i$ 窄窗**不付导数**。对任意指定的 $i$，选取该稿的有界逆矩阵系数 $b_l$，使
$$
      \left(\sum_l b_l W_{g_l}(y_j,t_j),
                    \sum_l b_l V_{g_l}(y_j)\right)
                    =\mathbf1_{\{i=j\}}(c_j,-d_j).
$$
仍可使用同一组 $2n$ 枚剖面。取 $\eta_\delta$ 如固定秩稿，$R_\delta(\mathbf s)=\prod_i\eta_\delta(s_i-s_i^0)$，并令
$$
          A_{\delta,l}=\mathfrak m_p(a^2 b_l H(\mathbf z)R_\delta).
$$
随 $\mathbf s$ 变化时 $\mathbf Z_p$ 一致 Lipschitz，常数只依赖各 $c_i,d_i$。这是因为在每槽
$|y_i-y_i'|\le |s_i-s_i'|/c_i$、$|t_i-t_i'|\le |s_i-s_i'|/d_i$。

给 $0<h\le h_0$，写
$$
          G_h(\mathbf z)=
             \sup_{|\mathbf z'-\mathbf z|\le h}
                    \big(|H(\mathbf z')|+h|\nabla H(\mathbf z')|\big).
$$
若 $0<\delta\le c_* h$，$c_*$ 充分小，在 $R_\delta$ 内相应的读数与原点读数相距至多 $h$。以 $A_{0,l}$ 表直接读原点的乘子，$G_h$ 在 $\mathbf Z_p(\mathbf s^0)$ 上求值，则逐概率有
$$
   |A_{\delta,l}|\le C a G_h,\qquad
   |A_{\delta,l}-A_{0,l}|\le C a(\delta/h)G_h,\qquad
   \Gamma(A_{\delta,l})^{1/2}\le
                                    C a\,\delta^{-1/2} h^{-1} G_h .
                                                                    \tag{5}
$$
最后一式由联合稿 (7) 首行。显式变分只有固定代价，删去第 $i$ 槽后其余槽仍对概率核积分。该槽改成 $p(dx)$，而 $p(dx)\le d_i^{-1}ds_i$，所以只付 $\|\eta_\delta\|_2$。即便 $n$ 较大也只出现这一个逆幂。

在正长度迹上固定 $R$，令
$$
        L_h=\|G_h\|_{L^2(\nu)}+e^{-cR}\|H\|_{C^1}.
$$
由 (1)–(2)，(5) 的三份范数依次至多为 $C L_h$、$C(\delta/h)L_h$ 和 $C\delta^{-1/2}h^{-1}L_h$。第三份这里取 $D$ 图，指数常数可减小。因为 (5) 的全部小参数均为逐点倍率，第二份的指数误差也带 $\delta/h$，所以这次允许在 $R$ 固定时将 $\delta$ 趋零。单磁情形由联合稿 (4) 也有这些估计，删掉指数项并对有限份 $u_j$ 共同使用即可。

取 $1/3<r<2/3$。对 $\delta\asymp h$ 的起始项和每个相邻二幂差作插值，差项的 $D^r$ 图至多 $C h^{-1}\delta^{1-3r/2}L_h$，故
$$
                  \|D^r A_{0,l}u_R\|\le C h^{-3r/2} L_h .
$$
在 (1) 的转动式中先用 $A_{\delta,l}$，按 $l$ 相加，导数落在 $H$ 的项恰为 $a^2\partial_iH$ 对 $R_\delta\,d\mathbf s$ 的平均。其余项至多 $C a G_h$，因 $dy_j,p(dy_j)$ 都受 $C ds_j$ 控制。先在固定 $R$ 下令 $\delta\downarrow0$，再在目标项将 $E_R$ 换到 $E$，得
$$
     \boxed{\quad
         \left|\int\partial_i H\,d\nu\right|
              \le C R^5 h^{-3r/2}
                        \big(\|G_h\|_{L^2(\nu)}+e^{-cR}\|H\|_{C^1}\big).
         \quad}                                                     \tag{6}
$$
单磁情形取 $R=1$ 并删掉指数项。这里 (6) 的邻域上确界不能无条件改成 $H$ 在 $\nu$ 下的二次范数。

## 斜截面的平方根

只需补充平方根密度稿在 (6) 下的热核估计。取足够大的周期盒，$P_t$ 为周期热核，$t=h^2$，置
$$
       q_t=P_t*\nu+t,\qquad Z_i=\partial_i\log q_t,\qquad
                H_i=P_t*Z_i,\qquad I(t)=\int |\nabla q_t|^2/q_t .
$$
对 $H_i$ 的相应邻域上确界有
$$
                      G_h^2\le C P_t*|Z_i|^2 .                     \tag{7}
$$
具体地，对欧氏热核 $p_t$ 及 $|w|\le\sqrt t$，
$$
   \int_{\mathbb R^n}
       \frac{(|p_t(x+w)|+\sqrt t\,|\nabla p_t(x+w)|)^2}{p_t(x)}
                  \,dx\le C_n .
$$
缩放至 $t=1$ 后配方，积分只含有界平移的 Gaussian 乘二次多项式。对周期和再作一次 Cauchy，得相同的周期核上盖。应用于卷积即证 (7)。从而 $\sum_i\|G_h(H_i)\|_{L^2(\nu)}^2\le C I(t)$。

在 (6) 取 $R=C_0(1+|\log t|)$，用 $q_t\ge t$ 及热核导数的固定逆幂上盖吸收指数误差。与平方根密度稿相同，
$$
      I(t)=-\sum_i\int\partial_i H_i\,d\nu,\qquad
      \sqrt{I(t)}\le C(1+|\log t|)^5 t^{-3r/4}.
$$
该稿由 (2) 至 (3) 的热核比较遂给 $f=\sqrt{d\nu/d\mathbf z}$ 在 $H^s$，任意 $s<1-3r/2$。周期盒内可取支撑附近的光滑平台再恢复到欧氏空间。由 $r$ 可任意靠近 $1/3$ 得 (3)–(4)。

## 同号近对的边界

这些结论尚未控制同一小团内两次取样的距离幂。例如取居中二点参考概率 $p=(1-w)\delta_{-a_0}+w\delta_b$，在右位置 $y=b$ 及 $1-w<t<1$ 上，用联合稿中对外变量连续的 $W_g$，
$$
        V_g=b g'(b)+(1-w)(g(-a_0)-g(b)),\qquad
        W_g=(1-w)(1-t)(g'(b)-g'(-a_0)).
$$
单枚标记的两行仍可独立，但两枚标记即使 $t$ 互相分开，落在同一右位置时仍至多给两行独立信息。故两点趋近的柱片可能需要越来越大的逆矩阵常数。这里没有对该退化作统一估计，未由 (4) 得出同号距离的幂率或完整 Comparator C。
