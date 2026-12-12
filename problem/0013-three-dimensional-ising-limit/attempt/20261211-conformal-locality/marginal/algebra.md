# 静止自旋的乘子多项式

采用 07 端[反向旋转 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md)、[内部二阶式 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md)、[内部图稠密性](../../20261211-ising-c4-07-radial-comparison/wave/product.md#内部测试的图稠密性)与 02 端[带权旋转导数 (1)](../../20261211-ising-c4-02-entropy/audit/mixed.md)及所列上游。以下先限于这些候选输入所用的伸缩不变概率。相比 07 端在调和波上读两个位置乘子，本页以带权旋转导数处理两侧稠密测试，再对同一乘子的任意次方递推。

## 记号与结论

在正质量内部偶扇区取 $M$、$J=MS$，自旋方向同 07 的[物理标架 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md)。二者强对易。设
$$
    D=(1+M^2)^{1/2},\qquad
    \mathcal V=\operatorname{Dom}D,\qquad
    \mathcal D=\mathcal V\cap\operatorname{Dom}(D^{-1}J).
$$
第二域以联合谱取最大定义域。$\mathcal V$ 用 $D$ 图范数，$\mathcal V^*$ 为反对偶空间。$J$ 将 $\mathcal D$ 映入 $\mathcal V^*$，对 $u,v\in\mathcal D$ 有 $\langle Ju,v\rangle=\langle u,Jv\rangle$，由共同谱截断可见。写 $G(f)=\int f(x)\mu(dx)$，$f$ 取实光滑紧支。引入
$$
   B(f,g)=G(xf'g'-(fg)')+G(f')G(g)+G(g')G(f).
$$
这些乘子彼此对易，保持 $\mathcal V$，可对偶作用于 $\mathcal V^*$，见 [02 内部型 (1)](../../20261211-ising-c4-02-entropy/review/internal.md)。内积第二槽线性。

存在 $\operatorname{Dom} D\cap\operatorname{Dom} J$ 的一份共同图稠密线性族 $\mathcal T$，使对 $u\in\mathcal T$、任意有限个 $F_i=G(f_i)$ 和任意实多项式 $P$ 有
$$
 \boxed{\begin{aligned}
    &P(F)u\in\mathcal D,\\
    &J P(F)u=P(F)Ju+\sum_i P_i(F)[J,F_i]u
              -\tfrac12\sum_{i,j}P_{ij}(F)B(f_i,f_j)u
                                     \qquad\text{于 }\mathcal V^* .
 \end{aligned}}                                                       \tag{1}
$$
下标表示偏导。还可把 $P$ 换成联合谱邻域上的实光滑函数。这里不假设 $G(f)$ 保持整个 $\mathcal D$。

## 两侧测试的加权自旋

按[内部二阶式的谱局部化](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md#谱局部化)取左右楔的推进 Gaussian 测试 $x_0$。可按[内部图稠密性](../../20261211-ising-c4-07-radial-comparison/wave/product.md#内部测试的图稠密性)各自在共同图中取可数稠密族。此处还要保证几乎每个 $(b,Y)$ 的内部值 $u$ 满足
$$
                           G(f)u\in\mathcal D .                     \tag{2}
$$
记 $b$ 为光向动量，$k$ 为横向动量，$a=(M^2+k^2)/(2b)$，反向零旋转为 $N$，推进为 $B_0$，正向零旋转为 $G_0=bY$，$Y=i\partial_k$。令
$$
         \psi=H_f x_0,\qquad H_f=bG(f(Y+\cdot)).
$$
先在全物理空间工作。由 02 的带权旋转导数，取其指数 $1/2$，
$$
      (1+a)^{-1/2} N\psi,\quad (1+a)^{-1/2} N k\psi\in\mathcal H .
$$
第二项用 $k\psi=H_f kx_0-iH_{f'}x_0$，平移导数仍是允许的测试。$[N,k]$ 是乘 $\pm i a$，而 $\sqrt a\psi$ 存在，故 $k(1+a)^{-1/2}N\psi$ 亦为向量。在任一 $b$ 正紧带上有 $(1+a)^{1/2}/D\le C_b(1+|k|)$，因此 $D^{-1} bN\psi$ 在该带二次可积。各式可先作有限质量、自旋、外动量紧片上的分布导数。这里 $N$ 与 $a$ 强对易，交换 $k$ 的计算只需分布恒等式，未声称 $N\psi$ 本身在 Hilbert 空间。

由 07 端[紧剖面图域](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md#用于紧支剖面)以及 $G_0H_f=H_fG_0$，$D^{-1} kB_0\psi$ 和 $D^{-1}aG_0\psi$ 在同一带上也为二次向量。具体 $B_0 H_f x_0$ 是同类项的和，再移一次 $k$ 即可。对后一项用 $D^{-1}a\le C_b(M+k^2)$、$G_0\psi$ 在 $\sqrt a$ 域，以及在 $H_fG_0x_0$ 上移两次 $k$。因 $J=bN+kB_0-aG_0$，得到 $D^{-1}J\psi$ 在每个 $b$ 正紧带为二次向量。$D\psi$ 由 $\sqrt a\psi$ 控制。将 $k$ 变换到 $Y$，$D,J$ 仅作用在内部空间，遂得 (2)，一开始剖面是 $f(Y+\cdot)$。

解释同时选取测试的步骤。带权导数在每个固定支撑紧集上对 $f$ 具有固定有限阶光滑半范数上盖。可用 02 的原证明，也可用闭图，因为 $H_f x_0$ 对 $f$ 在底空间连续，$N(1+a)^{-1/2}$ 为闭算子。其余几项同理。故可以同内部二阶式的傅里叶局部化，先对每只整数盒中带截断的可数 Fourier 模取满测集，平方和先乘充分大的逆多项式权。然后逐纤维用 $\mathcal D$ 的闭图取任意光滑紧支剖面。固定共同合格的 $(b,Y)$ 再平移剖面去掉 $Y$。这一点同时满足两侧测试的图稠密性和 (2)。

## 由平方递推

写 $F=G(f)$，$B=B(f,f)$。对两侧所选的 $x,u$，07 的内部二阶式给
$$
        \langle F^2 x,Ju\rangle
           =2\langle JF x,Fu\rangle
                         -\langle Jx,F^2u\rangle-\langle Bx,u\rangle .
                                                                    \tag{3}
$$
各项现在均只需 $\mathcal V^*,\mathcal V$ 配对，包括 $JF x$ 项。右侧连续于 $u$ 的 $\mathcal V$ 范数，左侧连续于共同图范数。对固定 $x$，由对侧图稠密性可将 $u$ 换成任意共同图向量。以 $D^{-1}$ 乘同时截断到有限质量、有限自旋的向量作测试，去截断便得
$$
        F^2 x\in\mathcal D,\qquad
        JF^2x=2FJF x-F^2 Jx-Bx\quad\text{于 }\mathcal V^*.           \tag{4}
$$
两侧可互换，取它们复线性张成为 $\mathcal T$ 即可。

关键是 (4) 一旦成为向量式，就可在**另一槽**换入 $u,Fu\in\mathcal D$ 的任意 $u$。把 (4) 与 $u$ 配对，使用 $F^2x,u\in\mathcal D$ 和 $Fx,Fu\in\mathcal D$ 移动 $J$，得
$$
           \langle Jx,F^2u\rangle=
                  \langle x,2FJF u-F^2 Ju-Bu\rangle
                              \qquad(x\in\mathcal T).
$$
右侧括号已在 $\mathcal V^*$。同一次稠密性及截断给 $F^2u\in\mathcal D$ 及 (4) 的 $u$ 版本。由此可不断用 $u=F^n x$，归纳得到
$$
       JF^n x=F^n Jx+n F^{n-1}[J,F]x
                         -\tfrac12 n(n-1) F^{n-2} B x .
$$
将 $f$ 取为任意实线性组合，按参数系数极化即得 (1)。未对 $\mathcal T$ 施加乘法不变性。

## 光滑函数

对 $u\in\mathcal T$，(1) 先给 $e^{it\cdot F}u$ 的公式。具体以幂级数逼近时，各 $F_i$ 在 $\mathcal V$ 和 $\mathcal V^*$ 上有界，故两端分别在 $\mathcal V$ 和 $\mathcal V^*$ 收敛。由图闭性可取极限。再由 [06 指数型上盖 (2)](../../20261211-c4-06-exterior-response/scalar/mass.md)，指数在 $\mathcal V$ 和 $\mathcal V^*$ 上的范数至多 $C(1+|t|)$。故 $J e^{it\cdot F}u$ 在 $\mathcal V^*$ 中也至多多项式增长，紧支光滑函数的 Fourier 反演即可取极限。给一般光滑函数先在联合谱的紧盒邻域截断。这个延拓只要求对每枚固定光滑函数成立，并未要求 (1) 中的二阶导数在后续逼近列上一致有界。
