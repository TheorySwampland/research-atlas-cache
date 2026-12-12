# 两对格对角线的四自旋比较

ising-max-10，Lacia。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。接[倾斜剪切 (1)–(2)](tilt.md)（15c44f35）。采用 t16y [双镜首项 (1)](../../20261211-scale-rigidity/mirror/stress.md)（Git blob 1220621f）、[去掉其余字符](../../20261211-scale-rigidity/mirror/whole.md)（ceb7e292）、[双点系数 (6)](../../20261211-scale-rigidity/mirror/positive.md)（2badf20f），t16v [分离定点矩](../../20261211-tangent-uniqueness/transport/dynamics-ratio.md#两种有限表)（50bdbc1c）、[面迹 Markov (1)](../../20261211-tangent-uniqueness/fk/sharp.md)（6c9d0da1），及各自候选前提。首项与点代表只在**连续切线**使用。没有把两格大小的测试当作连续首项。

## 原格

令 $R\in\mathbb N,\ 0<h<1/16,\ l=\lfloor hR\rfloor$，
$$
       a=l(e_1+e_2),\qquad b=l(e_1-e_2),\qquad
       z=R(e_2+e_3),\qquad G(w)=E[\sigma_0\sigma_w].
$$
只用两项四点
$$
 \begin{split}
       P_{R,h}&=E[\sigma_a\sigma_{-a}\sigma_{z+a}\sigma_{z-a}],\\
       Q_{R,h}&=E[\sigma_a\sigma_{-a}\sigma_{z+b}\sigma_{z-b}].
 \end{split}
$$
则
$$
 \boxed{\qquad
   \text{完整 Comparator C}\quad\Longleftrightarrow\quad
     \limsup_{h\downarrow0}\ \liminf_{R\to\infty}
                     \frac{P_{R,h}-Q_{R,h}}{h^6 G(2a)^2}\ \ge0 .
        \qquad}                                                      \tag{1}
$$
$h$ 可只取任一预定趋零列，如 $2^{-k}$。若 C 成立，实际有
$$
        \lim_{h\downarrow0}\limsup_{R\to\infty}
                \frac{|P_{R,h}-Q_{R,h}|}{h^6G(2a)^2}=0 .
$$
若失败，则有 $\epsilon>0$ 和同一整数列 $R_i\to\infty$，对每个充分小的固定 $h$，
$$
           \lim_{i\to\infty}
              \frac{P_{R_i,h}-Q_{R_i,h}}{h^6G(2a)^2}\le-\epsilon .
                                                                    \tag{2}
$$
所缺是 (1) 的下盖。尤其沿一列 $h\downarrow0$，每个 $h$ 充分大 $R$ 有同向不小于交叉，就足够。

## 短对的量级与双端替换

令 $D_l(u)=\sigma_{u+a}\sigma_{u-a}-\sigma_{u+b}\sigma_{u-b}$。关于第一轴坐标反号同时交换两项，保持两中心，故
$$
                   2(P_{R,h}-Q_{R,h})=E[D_l(0)D_l(z)].
$$
固定 $h$。任一实现实际切线 $X$ 的整数列上，将上式除 $G(Re_1)^2$ 得分离点核极限。写 $\mathcal D_h$ 为归一化磁场的同样差分插入，$a,b$ 分别换为 $h(e_1\pm e_2)$，$z_0=e_2+e_3$。$G(2a)/G(Re_1)\to K_X(2\sqrt2 h)$。以下证明，某共同 $\delta>0$ 下
$$
 \begin{split}
      E_X[\mathcal D_h(0)\mathcal D_h(z_0)]
        &=\lambda_X(h)^2 j_X(\sqrt2)
                         +O\left(h^{6+\delta}K_X(2\sqrt2h)^2\right),\\
      \lambda_X(h)&=-8h^2 f_X(2\sqrt2h),\qquad
                |\lambda_X(h)|\asymp h^3 K_X(2\sqrt2h).
 \end{split}                                                        \tag{3}
$$
其中 $f_X$ 为 t16y 正性稿 (6) 的远端应力响应系数。方向 $e_2$ 在单位分离轴 $(e_2+e_3)/\sqrt2$ 与垂直方向 $(e_2-e_3)/\sqrt2$ 上各有 $1/\sqrt2$，$e_1$ 不动。故 $T_{12}$ 与同分量的配对就是倾斜稿的 $j_X(\sqrt2)$，没有对第二个分量作镜像。

先用分离小壳作两端各自的点代表，壳半径取 $h$ 的固定充分小倍，按符号群对称化。每个单磁代表上确界至多 $C\sqrt{K_X(h)}$，故每端差的二次范数至多 $C K_X(2\sqrt2h)$，支在各自 $3h$ 球内。代表也可先按小概率窗作，在固定 $h$ 送窗宽到零。相对自身中心，差关于第一、第二坐标镜各奇，磁翻号偶。由 t16y 双镜 (1) 在固定外半径例如 $1/4$ 上，条件到球外的差与 $\lambda_X(h)$ 倍应力外代表的二次误差至多
$$
                    C h^{3+\delta}K_X(2\sqrt2h) .
$$
这里 $\ell_{12}$ 对两项分别为 $-4h^2 f_X(2\sqrt2h)$ 与 $4h^2 f_X(2\sqrt2h)$，下盖来自同稿系数的双边比较。该响应按外给条件一致，故点壳代换可在取系数前作。

再把两端分别条件到同一张垂直平分面的面迹，其可从各自球外读取。误差仍有上述二次上盖，主项范数至多 $Ch^3 K_X(2\sqrt2h)$。两端分属两开半空间，面迹条件独立给乘积恰等于两投影的普通实内积。相同说法适用于应力的两个固定小壳代表。这样每份误差均另乘了另一端的三次小量，得 (3)。

## 回到全部量词

若 C 成立，固定点上 $j=0$，按 (3) 及任意整数列可抽取实现列得绝对值版本。若失败，[倾斜稿](tilt.md)给一枚非固定切线单位距 $j<0$，换单位后仍是实际切线，且可让 $j_X(\sqrt2)<0$。取它的一条实现整数列，用 (3) 的**同一**系数下盖及误差即为 (2)。未主张对随 $i$ 任意变小的 $h_i$ 一致。

故在上述工作稿前提下，只欠 (1) 中一侧的真实原格比较。若取得，先得所有实际切线固定，再用 07 [局部长度](../../20261211-ising-c4-07-radial-comparison/drift/length.md)和[固定点共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)选出同一归一化场律。用一枚固定严格正高斯窗的 $M_a$ 真实标准差倒数作确定正归一，全部实格距 $a\downarrow0$ 时在实 Schwartz 强对偶上弱趋同一非零律，全部有限列实 Schwartz 混合矩趋这份律的对应矩。任意其他确定正归一沿任意格距列若有非零弱极限，则为同一律的正倍数，无须附加矩前提。这里的 $h^6$ 是双镜测试的尺度，不是磁化归一的纯幂。
