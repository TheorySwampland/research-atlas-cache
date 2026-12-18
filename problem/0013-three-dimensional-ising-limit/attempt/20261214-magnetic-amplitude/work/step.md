# 原格一步变化等于边际插入的一阶响应

承接[方向与速度](tangent.md)和[分离窗响应](contact.md)，使用同一张局部图表、同一固定倍率 $B$ 及同一套单磁腿。记
$$
      F_j(\mathbf h)=
        \frac{E\prod_{a=1}^n M_{R_j}(h_a)}
             {(E M_{R_j}(p_1)M_{R_j}(p_2))^{n/2}},
           \qquad \mathbf p=(p_1,p_2)
$$
为实际原格分离窗读数。维数三标量空间 $E$ 上用球面二次内积，$c$ 为[三点系数](contact.md)。以下是本页两个结论。
$$
 \boxed{\begin{aligned}
     D\Gamma(0)[v]&=4\pi(\log B)c(v) \qquad(v\in E),               \tag{1}\\
     F_{j+1}(\mathbf h)-F_j(\mathbf h)
         &=\mathcal L_{f(x_j)}(\mathbf h)+o(w_j)
                       \qquad\text{在慢支上}.                     \tag{2}
 \end{aligned}}
$$
即使 $E$ 有多个方向，它们也使用同一套 $\mathcal L$。由[分离窗响应 (6)–(7)](contact.md)，固定有限组分离窗就有
$$
      c_0 w_j\le\max_{\mathbf h}|F_{j+1}(\mathbf h)-F_j(\mathbf h)|
                         \le C_0 w_j .                             \tag{3}
$$
符号按倾斜 $+O_v$ 约定，$\Gamma$ 是向粗尺度的磁均值首增益对数。

## 后验递推的固定长度项

这里具体用[后验 (1)–(5)][posterior]、[磁腿 (2)–(6)][leg]、[分离磁矩 (1)–(7)][moment]和[实参数差 (3)–(4)][regular]。记
$$
 V_{j+1}=\mathcal N_{q_j}(V_j),\qquad
    d_j=\log a_{q_j}(V_j),\quad V_0=H,
$$
$\nu_j$ 为实际字母律。$\mathcal N$ 在固定超平面上统一压缩。用分离磁矩稿的 $M_l(V)$ 记支撑在第 $l$ 层尺度的字母读数乘积，$U_l(q,V)$ 记对它作后验和逐腿分别作后验再相乘之差。它们均依赖 $\mathbf h$。令
$$
 \begin{aligned}
  T_{j}(\mathbf h)&=e^{-n\sum_{i<j}d_i}\nu_0 M_j(H)\\
     &=\nu_j M_0(V_j)
         +\sum_{l=1}^j e^{-n\sum_{i=j-l}^{j-1}d_i}\,
                            \nu_{j-l+1} U_l(q_{j-l},V_{j-l}).      \tag{4}
 \end{aligned}
$$
右侧为精确展开。若 $q_i$ 全换成同一个小 $q$，$\nu_i$ 换为 $\omega(q)$，$V_i$ 从 $H$ 按同一冻结规则迭代，等式仍成立，因为 $\omega(q)P_q=\omega(q)$。不需要把冻结序列当作实际分块。下面用下标星表示 $q=0$。

给出极限与一阶差的控制细节。固定 $l$ 的 $M_0$、$U_l$ 都在所用空间中可微，直接用[单表稿](record.md)的固定阶后验微分和读数多线性。对实际端点和基准处，有
$$
 \begin{split}
  &\|U_l(q,V)\|_{\mathcal D_u}
          \le C_A B^{-Al},\\
  &\|D U_l(q,V)\|_{\infty}
          \le C_A B^{-Al} \qquad(A>0).                             \tag{5}
 \end{split}
$$
第二行的上确界导数见[分离磁矩 (2)–(3)][moment]的实差商证明。第一行只在实际端点和基准使用。具体地，截到每腿宽 $\epsilon B^l$ 时，隐藏状态的混合给 $C(1+B^l)^C e^{-c\sqrt{B^l}}$ 的实参数上确界，二阶导数的多项式上盖给一阶导数同样形式。对距总支撑超过 $C_{\mathbf h}B^l$ 的外字母变化另有指数尾。第一行使用实际核及基准的纯指数隐藏混合，即将其中的 $e^{-c\sqrt{B^l}}$ 换成 $e^{-cB^l}$，足以支付 $e^{u\sqrt{C_{\mathbf h} B^l}}$。因此固定 $u$ 和 $B$ 后仍可改变分离窗。

## 冻结一次变分

写 $V(q)$ 为压缩不动点，$\Gamma(q)=\log a_q(V(q))$。在冻结的 (4) 中令 $j\to\infty$，在 $q=0$ 处分别取函数值及任意一阶导数。所得两项就是将右端换成 $\nu=\omega(q), V_i=V(q), d_i=\Gamma(q)$ 并将和延至无穷时的零阶、一次系数，分别记作 $T_*(\mathbf h),T'_v(\mathbf h)$。仅对每个固定 $l$ 求导，随后求和。理由如下。

* 压缩和二阶光滑性给出冻结 $V_i$ 与其一阶导数向 $V(q)$ 与相应导数的几何收敛。对导数差，下一步至多为原差乘 $\kappa_0<1$ 加 $C\kappa_0^i$，可略放大收缩率。故 $\sum_{i<j}d_i$ 在基准处和其一阶变分分别为 $j\Gamma(0)+O(1)$ 与 $j D\Gamma(0)[v]+O_v(1)$，两个余项均收敛。
* 各分母倒数在长 $l$ 的段上至多 $e^{C l}$，微分再乘 $C_v(1+l)$。$\omega'(0)$ 作用于未微分的 $U_l$ 时用 (5) 第一行，第二行只和概率 $\nu_*$ 配对。因此可支配求和，无须对整份冻结磁场律求解析延拓。

取 $\mathbf h=\mathbf p$。由 $\Gamma(0)=-\Delta\log B$ 及[分离窗 (3)](contact.md)，(4) 第一行的基准值有正极限。其对数微分有界，故
$$
      \frac{D\omega(0)[v]\,M_j(H)}{\nu_* M_j(H)}
                         = 2 j D\Gamma(0)[v]+O_v(1).
$$
另一方面这是[分离窗 (3)](contact.md)中 $L=B^j$ 的对数微分，等于 $8\pi c(v)j\log B+O_v(1)$，得 (1)。对任意 $\mathbf h$，用参考窗除去所有增益，再由该稿 (6)，得到
$$
  T_*(\mathbf p)^{-n/2}\left(T'_v(\mathbf h)
        -\frac n2\frac{T_*(\mathbf h)}{T_*(\mathbf p)}
                           T'_v(\mathbf p)\right)=\mathcal L_v(\mathbf h).
                                                                        \tag{6}
$$

## 把冻结微分作用到实际一步

以下在[慢支 (1)–(3)](tangent.md)。沿 $f(x_j)/w_j\to v$ 的任意列，对每个固定整数 $h$，
$$
 \begin{aligned}
  V_{j+h}&\to V(0),&
        (V_{j+h+1}-V_{j+h})/w_j&\to DV(0)[v],\\
  d_{j+h}&\to\Gamma(0),&
        (d_{j+h+1}-d_{j+h})/w_j&\to D\Gamma(0)[v],\\
  \nu_{j+h}&\to\omega(0),&
        (\nu_{j+h+1}-\nu_{j+h})/w_j&\to D\omega(0)[v].
 \end{aligned}                                                       \tag{7}
$$
前两行向前压缩，第三行向后压缩。以第一行为例，作相邻步差，得到 $V$ 差乘一个范数 $\le\kappa_0$ 的算子，再加 $q$ 差乘有界算子。系数由沿线段积分取到，趋于基准偏导数。向过去展开，$i$ 步以外的项除以 $w_j$ 至多 $C(\kappa_0 e^\epsilon)^i$ 的几何尾，因[慢支 (3)](tangent.md)，初值项至多 $C\kappa_0^j/w_j=o(1)$。每个固定偏移上的 $q$ 商趋于 $v$，故极限满足冻结不动点差分的线性方程。第三行对 $\nu_j=\nu_{j+1}P_{q_j}$ 向未来同做。相同估计给三份相邻差的范数上盖 $Cw_j$。零阶收敛用趋零的输入与均匀压缩。


把 (7) 代入 (4)，固定 $l$ 的相邻差除以 $w_j$ 趋于上述冻结导数项。对所有 $l\le j$，由 (5)、实参数差商、相邻差上盖和[慢支 (3)](tangent.md)，所得商不超过
$$
         C_A (1+l)e^{Cl+\epsilon l} B^{-Al}.
$$
$\nu$ 差作用在实际 $U_l$ 上，其余差只需上确界。新加的 $l=j+1$ 项任意指数小。得 $T_j\to T_*$，$(T_{j+1}-T_j)/w_j\to T'_v$。由[分离磁矩 (7)][moment]，实际 $F_j$ 与 $T_j(\mathbf h)/T_j(\mathbf p)^{n/2}$ 相差 $O(B^{-\zeta j})=o(w_j)$。由 (6) 后者的差商趋于 $\mathcal L_v(\mathbf h)$。每列可取方向收敛子列，故得 (2)，用有限表单射即得 (3)。

尤其对任意固定 $\lambda>0$，令 $D(R)=E M_R(p_1) M_R(p_2)$，则
$$
    \log\frac{D(\lambda R_{j+1})/D(R_{j+1})}
                   {D(\lambda R_j)/D(R_j)}
           =8\pi(\log\lambda)c(f(x_j))+o(w_j) .                    \tag{8}
$$
这是有号公式。它单独不能在 $c(f(x_j))=o(w_j)$ 时给速度下界。

[posterior]: ../../20261211-ising-c4-02-entropy/balance/posterior.md
[leg]: ../../20261211-ising-c4-02-entropy/balance/leg.md
[moment]: ../../20261211-ising-c4-02-entropy/balance/moment.md
[regular]: ../../20261211-ising-c4-07-radial-comparison/orbit/regular.md
