# 单侧下端改善平面低质量波的常数

Lacia，ising-max-02。用[欧氏盘的平面波 (1)–(4)](disk.md)的输入、[逐切线二次矩 (1)](../review/orbit.md)（Git blob 39dc20aac097）、[剖面速度 (1)](../review/local.md)和 03 [偶短长度 (1)][even]（b34a895d542f）。以下只对有效真空腿求一个长度矩，省去控制两侧模对数高次幂的费用。

## 一枚局域元

$H=(a+b)/\sqrt2$，$B=b(Y^2+\Lambda^2)$。$A$ 定位在以原点为心、半径 $L\ge1$ 的菱形，$B_A=\max(\|A\Omega\|,\|A^*\Omega\|)$。$A$ 可为有界局域元，或平面二次可积读数的乘法。则
$$
       \boxed{\qquad
       \|\sqrt B\,e^{-\tau H}A\Omega\|
                          \le C L\tau^{-1/2} B_A,\quad 0<\tau\le1 .
         \qquad}                                                     \tag{1}
$$
不截 $a,b$，各切线统一。

选普通楔 $W$ 的平移 $W_0$，其棱坐标取 $(u_*,v_*)=(C_1L,-C_1L)$，$C_1$ 固定充分大。以同一棱取剖面 $c y^2$ 的右截锥 $W_1$，$c=c_1/L$ 充分小。再取以相反棱为顶的普通左楔 $W_2$。这三个区域均含半径 $2L$ 的中心菱形，由 $v-v_*>c y^2/(1+2c(u-u_*))$ 的直接代入可见。用 $K_i=-\log\Delta_i/(2\pi)$。令 $w=e^{-\tau H}A\Omega$，则
$$
       \langle w,K_iw\rangle\ge-C B_A^2,\qquad i=1,2 .
$$
事实上沿**普通时间一条轴**用[模尾 (1)](../domain.md)的证明，实轴 $|t|<L/2$ 上 $e^{itH}A\Omega$ 在相应 Tomita 图内，故投到 $K_i<-s$ 有 $B_A e^{-\pi s}$。从 $i\tau$ 看该区间的调和测度有正下盖，得共同指数尾。模域本身先用原稿的非一致两侧界。另由两个相反普通楔的几何生成元，$K_0+K_2=C_2 L H$，坐标只改变正常数。两截锥的差为
$$
             K_0-K_1=c\,U_* B U_*^*,\qquad U_*=e^{i(u_*a+v_*b)}.
$$
前一等式用推进和平移，后一等式用剖面相加的仿射群公式。取期望得 $\|\sqrt B\,U_*^* w\|\le C L\tau^{-1/2} B_A$。

最后 $b$ 与 $B$ 强对易，沿 $a$ 平移用
$$
          \|\sqrt B e^{isa}v\|
                  \le\|\sqrt B v\|+C|s|\|\sqrt a\,v\| .              \tag{2}
$$
先在 $b$ 有界带用 $B_N=H_{y^2/(1+y^2/N^2)}$。$\Gamma_a(B_N)\le2 B_N$，由 $e^{itB_N}$ 共轭后的 $a$ 非负二次型判别式，沿 $s$ 微分 $B_N$ 期望在取平方根后至多 $C\|\sqrt a\,v\|$。可先对 $a$ 光滑向量及加正数的期望作，再由图稠密和积分送极限。单调增大 $N$，再放开 $b$，得 (2)。因此撤去 $U_*^*$ 后仍有 (1)。

## 随角阶升高的窗

用[平面波稿](disk.md)的 $v_t$，取 $n\ge1,\ \tau=1/n$。则在 $b\ge c n$ 上该稿 (1) 的两个多项式费用均可改为固定常数，$c>0$ 固定。若 $F$ 翻号偶且去真空，任意固定 $\theta<1/2$ 有
$$
                 \|\mathbf1_{b\ge c n} E_u v_{1+\tau}\|
                                  \le C_\theta u^\theta,
                                  \quad 0<u\le1 .                    \tag{3}
$$
证明只需将该稿 (4) 用本页 (1) 改成
$C L^{-\alpha}\min(1,CL/R)$。故对奇部按 $r^{\delta_++\eta}$ 求和只需 $\delta_++\eta<\alpha$，对偶部按 $r^\theta$ 求和只需 $\theta<\alpha$。两者均满足。对 $u\le1$，$n$ 和 $c$ 没有与之相关的限制。

在[阶乘稿 (4)–(5)](harmonic.md)中取 $n=j+1$，扩大所用窗至
$$
              |b-\sqrt2 n|\le\tfrac12\sqrt n,\qquad |k|\le\sqrt n.
$$
其 $db\,dk/b$ 测度可比一，而 $e^{tE}b^{-j}\le C\sqrt n\,2^{-j/2}/j!$ 仍成立。确实 $b$ 的两项 $t b/\sqrt2-j\log b$ 在中心的一阶导数为 $O(1/n)$，二阶导数同阶，横向代价有界。故该稿 (5) 右边可改为
$$
                          C\sqrt{j+1}\,2^{-j/2}/j! .                 \tag{4}
$$
在该稿 (1) 的算子范数上界也只付 $C\sqrt{j+1}$。因为 $\lambda_j$ 是等变映射，其在同一等型空间上为重数空间的一枚线性泛函张恒等，算子范数即所有等距等变单副本上标量的上确界。这个改进不需要知道最高角系数有无极限。

[even]: ../../20261211-ising-c4-03-even-channel/cone/even.md
