# 两枚小端投影与磁乘子的实边

Lacia。三维最近邻临界零场自由态。使用 07 [近单点零质量列 (1)–(2)][low]、02 [长度有限传播][speed]、[参考长度 (3)–(6)][ref]、[伸缩乘子 (1)][symbol]和[无零长度](exclude.md)的候选前提。第一节落实 07 [小端投影的设想][plan]。第二节把它施于右半轴幂波。下文的 $S$ 是静止自旋。

另采用 t16v [短真长度幂界](../../20261211-tangent-uniqueness/harnack/rotation/length.md)时，以下 (1) 有正幂上盖，并可进一步取得[负高度的角能量图延拓](lower.md)。

## 小端投影

令 $M$ 为内部质量，$\Lambda$ 为真长度，$M,S$ 强对易。固定任意 $C<\infty$，则
$$
    \boxed{\quad
        b_C(a)=\sup_X\left\|
             \mathbf1_{\Lambda\le1}
             \mathbf1_{\{M\le a,\ |MS|\le C a\}}\right\|
                      \longrightarrow0\qquad(a\downarrow0) .
           \quad}                                                    \tag{1}
$$
上确界取单位距归一的全部实际切线。因可换单位，长度一可换为 $r>0$，质量门槛同时改为 $a/r$，自旋乘质量的门槛改为 $C a/r$。

若否，取 $a_i\downarrow0$，在相应实际切线上取单位向量 $w_i$ 支在 $\Lambda\le1$，令 $E_i=\mathbf1_{M\le a_i,\ |MS|\le C a_i}$，使 $\|E_i w_i\|\ge b>0$。可取 $s_i\to\infty$，$s_i a_i\to0$，使 $s_i M$ 在 $w_i$ 上的每个正紧带的谱质量都趋零。确实把 $\log s$ 限在 $[\tfrac14,\tfrac34]\log(1/a_i)$，在该段排入个数与宽度都趋无穷的互离小段，对 $-\log M$ 的概率选一枚质量最小的小段，取其中点即可。

取偶非负光滑概率窗 $\rho$ 支在 $[-1,1]$，令 $h=\widehat\rho$。则
$$
       u_i=h(s_iM)w_i,\qquad \|E_i u_i\|\ge b-o(1),\quad
       \mathbf1_{\Lambda\le1+s_i}u_i=u_i .
$$
第二条用 $h(0)=1$，第三条用[余弦传播][speed]。对每个 $\epsilon>0$，$\|\mathbf1_{s_i M>\epsilon}u_i\|\to0$，先截正紧带，再用 $h$ 快降去掉高端。故可取慢增的 $t_i\to\infty$，仍有 $t_i s_iM$ 在 $u_i$ 上依概率趋零。

再令 $t_i s_i a_i\to0$，把长度除以 $t_i s_i$，质量乘 $t_i s_i$。这给另一列实际切线，归一化后的 $u_i$ 的长度至多 $(1+s_i)/(t_i s_i)$，而质量依概率趋零。原 $E_i$ 上的 $|MS|$ 在新单位下至多 $C t_i s_i a_i$，保有范数至少 $b-o(1)$，与 07 [近单点零质量列][low] 矛盾。这里不主张原长度门槛为一、原质量趋零而原 $|MS|$ 门槛固定不变的版本。

## 上半平面薄带

固定任一[磁权概率](../../20261211-ising-c4-02-entropy/weight.md)，$d=1/2+\delta,\ \nu=1-\delta$，取增广网。令 $\mathfrak m(z)$ 是对数参考长度到对数真实长度的向量乘子。存在与磁权无关的常数 $C_0$，使对 $t\in\mathbb R,\ 0<\eta\le1,\ A\ge1,\ 0<a\le1$ 有
$$
  \boxed{\quad
    \left(1-\|\mathfrak m(t+i\eta)\|^2\right)^{1/2}
         \le b_0(a)+C_0\sqrt\eta
                      \left(\sqrt{1+\log A}+\frac{1+|t|}{a A}\right).
         \quad}                                                     \tag{2}
$$
特别在 $\eta\log(2+|t|)\to0$ 时，$\|\mathfrak m(t+i\eta)\|\to1$，取 $A=1+|t|$ 后先取上极限再送 $a\downarrow0$。由[无零长度](exclude.md)，边值几乎处处为单位向量，Poisson 方差恰为
$$
 \int_{\mathbb R}
   \|\mathfrak m(v)-\mathfrak m(t+i\eta)\|^2
          \frac{\eta\,dv}{\pi((t-v)^2+\eta^2)}
           =1-\|\mathfrak m(t+i\eta)\|^2 .                          \tag{3}
$$
故右侧的消失还给出实轴任一紧段上的消失平均振荡，按长度 $2\eta$ 的小区间计算。均值和左右边界代表都在各自的角空间内，消失速率可对磁权一致。没有由此取得逐点连续性。

证明 (2)。用 02 [伸缩乘子 (1)][symbol]的右端幂波，在 Lebesgue 参考长度 $R$ 上它是
$$
           p(R)=\sqrt{2\eta}\,\mathbf1_{R>1}R^{-1/2+it-\eta}.
$$
记 $L$ 为等距磁嵌入，含从参考长度回到磁质量的酉变换。由该式，$\|\mathbf1_{\Lambda\le1}Lp\|^2=1-\|\mathfrak m(t+i\eta)\|^2$。取光滑实 $\chi$，在 $[0,1]$ 为零，在 $[2,\infty)$ 为一，$0\le\chi\le1$，令 $p_A(R)=\chi(R/A)p(R)$。于是
$$
 \begin{aligned}
       \|p-p_A\|^2 &\le 2\eta\log(2A),\\
       \|M L p_A\|^2
         &=\int_0^\infty \left(|p_A'|^2+
                    (\nu^2-1/4)R^{-2}|p_A|^2\right)dR
            \le C_0^2\eta(1+|t|)^2/A^2 .
 \end{aligned}
$$
第二行由[参考磁波][ref]的质量平方在开半轴的微分式给出，先在大端光滑截断，右端对逼近差趋零。$Lp_A$ 在每条切线上都是自旋零的波。先对质量不超过 $a$ 的部分用 (1) 再作磁权积分，余项用第二行除以 $a^2$，得 (2)。最后 (3) 由向量 Poisson 公式展开平方即得。

[low]: ../../20261211-ising-c4-07-radial-comparison/commutator/low.md
[plan]: ../../20261211-ising-c4-07-radial-comparison/commutator/README.md#质量与长度的共同小端
[speed]: ../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试
[ref]: ../../20261211-ising-c4-02-entropy/scalar.md#参考磁波
[symbol]: ../../20261211-ising-c4-02-entropy/loss/symbol.md
