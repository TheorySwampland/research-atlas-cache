# 平滑前后的熵差在两端的量级

取[一对位置](pair.md)的记号及其所引候选输入。固定不同的点 $z_1,\ldots,z_m$，$m\ge2$，给正权 $w_i$、$\sum w_i=1$，令 $\mu=\sum_i w_i\delta_{z_i}$，$h=\mathcal H(w)>0$。定义
$$
    \Phi_R(t)=\mathcal E_R(\mu*\gamma_t)-\mathcal E_R(\gamma_t),
       \qquad \Delta(R)=J_R(\delta_0,1).
$$
记 $g_r^2=G(\lfloor r\rfloor e_1)$。$t$ 控制高斯云的宽度，和格半径 $R$ 是两个参数。本页在两端给量级，并确定一个真概率分布。$0\le\Phi_R(t)\le h$ 来自[位置稿 (12)](pair.md)。

## 高斯对的严格余量

对充分大实半径有
$$
                 0<c\le \Delta(R)\le3-c.                           \tag{1}
$$
为说明下界，把每个 $x\in\mathbb R^3$ 唯一写为 $(i-a)/R$，$a\in[0,1)^3$。令 $v_i=R^{-3}\gamma_1(x)$，
$$
       U_R(x)=\log\big(d_i(v)/g_R\big),
$$
其中 $d_i$ 是[单站定标](optimum.md)。由[熵稿 (1)](entropy.md)的 Euler 式和[位置稿 (9)](pair.md)，
$$
          \int U_R\gamma_1=-\mathcal E_R(\gamma_1)-\log g_R=O(1).
$$
上盖也可直接从高斯分组尾界得到。由[高斯稿 (5)](gaussian.md)所用行和界和 $d_i(v)\le C\sqrt{(\sum v_j)(Gv)_i}$，
$$
             U_R(x)\le C-\tfrac12\log(1+|x|).
$$
故 $U_R$ 在 $\gamma_1$ 下的方差有统一严格正下界，取一块充分远而固定的环带即可。

另一方面，[核稿 (7)](kernel.md)和同时平移中心给
$$
          \nabla U_R(x)=-E_{\Pi_{R,\gamma_1}}[Y\mid X=x].
$$
在格胞壁上两侧的坐标标签相差一次格移，函数值相接。此等式也可在弱导数下使用。确实，在每个闭格胞上先作有限站截断，在固定 $i$ 的行对其余站求和。行和为一，对一阶位置矩可用 $P(i,j)\le v_j/v_i$ 和高斯尾支配；由[链稿的截断论证](chain.md#撤去截断)得极限。$d_i\ge v_i$ 保证固定 $R$ 时平方可积。令 $P$ 表 (1) 的位置转移，即[位置稿 (1)](pair.md)的条件期望算子。它在 $L^2(\gamma_1)$ 上是半正定收缩。高斯 Poincaré 遂给
$$
    0<c\le\operatorname{Var}_{\gamma_1} U_R
       \le\|P x\|_{L^2(\gamma_1)}^2
       \le\langle x,P x\rangle_{L^2(\gamma_1)}=\Delta(R).
$$
上界用 $3-\Delta(R)=E|X-Y|^2/2$。对每一格胞平移，给高斯权自身用[链稿 (8)](chain.md)的证明。该步只需高斯上盖与单位球的质量下盖，并未用极大点方程。它给一枚固定大球内有统一质量的 $B$，以及同一大球内从任意站到 $B$ 的正下盖。$B$ 可取为一枚小格，选大球中距该小格至少固定正距的站作第一端，得到 $E|X-Y|^2\ge c$。这一步用两团合并的输入。

## 宽云端

当 $t$ 充分大，$R\sqrt t$ 充分大，
$$
 \boxed{\quad
   \Phi_R(t)=\frac{\operatorname{Var}(\mu)}{6t}\,\Delta(R\sqrt t)
                      +O_\mu(t^{-2})\asymp_\mu t^{-1}.
 \quad}                                                            \tag{2}
$$
把点表平移到均值零，换成半径 $L=R\sqrt t$，把点乘 $b=t^{-1/2}$，高斯宽度恢复为一。记 $f_b=\mu_b*\gamma_1$。对 $E_q$ 的一阶切平面误差先逐格用[熵稿 (3)](entropy.md)上盖，再作中心平均。上盖是两张连续密度的相对熵，因为格上两个总质量可能不同，完整的上盖为 $\sum(v\log(v/v_0)-v+v_0)$，积分后两项总质量抵消。故
$$
   0\le \int(-1-U_L)(f_b-\gamma_1)-\Phi_R(t)
        \le\mathrm{KL}(f_b\Vert\gamma_1)
        \le\int (f_b-\gamma_1)^2/\gamma_1
        =O_\mu(b^4).
$$
已删去一阶导数中的常数 $-\log g_L$。末式可由两份独立点 $Z,Z'$ 的 $E\exp(b^2 Z\cdot Z')-1$ 直接计算。

在 $L^2(\gamma_1)$ 中展开 $f_b/\gamma_1$ 至三次，余项 $O_\mu(b^4)$。一次项为零，三次项因 $U_L$ 的中心反射不变性不贡献。$U_L$ 减去均值后的二范数至多 $\sqrt3$，故余项一致。二次项对任意二阶矩阵按立方对称性只读迹。由[位置稿 (3)](pair.md)对 $\Delta_x\gamma_1$ 的一阶变分恰为 $\Delta(L)$，故系数为 $b^2\operatorname{Var}(\mu)\Delta(L)/6$。

## 窄云端

对 $t$ 充分小、$r=R\sqrt t$ 充分大，
$$
      \boxed{\quad
            h-\Phi_R(t)\asymp_\mu g_R^2/g_r^2 .
      \quad}                                                       \tag{3}
$$
本步另采用[两团稿 (1)–(2)](../../20261211-tangent-uniqueness/defect/merge.md)的奇偶投影和三次主项。各团取[位置稿 (12)](pair.md)中的原格高斯 $v^k$。截到半径 $l=r t^{-1/16}$，如该稿所证，对总熵损失的影响至多 $C_\mu\exp(-c t^{-1/8})$。由 $g_R^2/g_r^2\gtrsim (r/R)^3$ 这可吸收。

记 $a_k=q(sv^k)$、$a=\sum_k a_k$，截断后 $a g_R\le C_\mu g_R/g_l=o(1)$。条件于各团半径 $c_\mu R$ 的不交外格面。每团均值一的磁化指数权的条件均值为 $1+u_k+e_k$，其中 $u_k$ 奇，$e_k$ 偶且中心化。由上述奇偶投影，
$$
          \|u_k\|_\infty\lesssim_\mu a_k g_R,\qquad
          \|e_k\|_\infty\lesssim_\mu(a_k g_R)^2.
$$
故所有团相乘后的均值为 $1+O_\mu((a g_R)^2)$。在产品的远端泛函中，单独一份 $u_k$ 给 $a_k$，其余能贡献的项有奇数份 $u$，且需另有一份 $e$ 或另外两份 $u$。由大盒远端一次范数上盖，误差至多 $C_\mu (a g_R)^3/g_R$。除回均值，得
$$
       0\le a-q(s\sum_k v^k)\lesssim_\mu g_R^2 a^3 .                \tag{4}
$$
对 $0<s\le1/g_r$ 用 $a\le C_\mu s$。置 $v=s g_r\ge1$ 时，有
$$
          a\le C_\mu g_r^{-1}(1+\log v)^{3/4}.
$$
事实上各团在半径 $C r\sqrt{1+\log v}$ 内的磁荷由该半径的局部上盖控制。$\chi$ 单调给 $1/g_{Mr}\lesssim M^{3/2}/g_r$ 于 $M\ge1$。其外用质量乘 $s$，取 $C$ 充分大。故 $\int a^3\,ds/s^2\lesssim_\mu1/g_r^2$，这证明 (3) 的上盖。

下界只保留任两团的损失，其余合并损失都非负。在 $s\in[1/g_r,2/g_r]$，两团各自 $a_k\gtrsim_\mu1/g_r$，由单窗线性下盖 $q(sv^k)\ge s(\sum_i v_i^k)\exp(-s^2Q(v^k)/2)$，且 $Q(v^k)\lesssim_\mu g_r^2$。两团三次主项给损失至少为 $c_\mu g_R^2/g_r^3$，积分即得 (3)。所有界都可先对固定中心平移使用，再求平均。

## 中间段的严格性

任意固定紧正时间段 $[a,b]$ 上，在 $R$ 足够大时
$$
                0<c_{\mu,a,b}\le\Phi_R(t)\le h-c_{\mu,a,b}.         \tag{5}
$$
后一式直接由[熵稿 (5)](entropy.md)后面的对角式。任两枚高斯的最小公共表 $v^\wedge$ 给合并损失下盖 $2\log2\sum v^\wedge$，中心平均后两团的重叠积分在这个紧段严格正。

前一式只需对两枚不同的平移证明严格 Jensen 差，再用凹性将其乘以所选两枚的质量和。以 $p=\gamma_1$、$p_d=\gamma_1(\cdot-d)$ 记换宽后的两窗，$d$ 在避开零的固定紧集内，半径 $L=R\sqrt t$。设
$$
        e(s)=\mathcal E_L((1-s)p+s p_d),\qquad 0\le s\le1 .
$$
有 $e(1)=e(0)$，且 $0\le-e''(s)\le C$，后者由[熵稿 (3)](entropy.md)的 Shannon 上盖，在 $s\le1/2$ 时至多 $2\int(p_d-p)^2/p$，后半段交换角色。只需证明 $e'(0)=\int U_L(p-p_d)$ 有统一严格正下界，因为这样在足够短的首段上 $e(s)-e(0)\ge c s$，凹性再传到任意指定内点。

若没有统一下界，可取 $L\to\infty$、$d\to d_*\ne0$，并取 $U_L$ 在 $L^2(\gamma_1)$ 的弱极限 $U$。由 (1) 证明中的均值与方差界，这是允许的。按[高斯稿 (3)](gaussian.md)的镜面序，$U_L(x)\ge U_L(x+k e_i/L)$ 在 $|x_i|\le|x_i+k/L|$ 时对每个整数 $k$ 成立。确实两点属于同一张平移表，镜面恰取在两个格站中间，沿每个镜对靠近高斯中心的一边场较大。无限表用对称耗尽及固定坐标导数的连续性传递。把 $k/L$ 取到任意给定实数的邻近网点，在严格不等式的区域乘紧支非负测试传给极限。对位移积分并用 Fubini，得 $U$ 在几乎处处的每根坐标线上随绝对值非增，且关于原点对称。上面的径向上盖也传递给 $U$，故这些线上不是常函数。

标准一维高斯平移非零距离后，绝对值在每个正阈值处的尾概率严格增大。逐坐标积分，得 $\int U p>\int U p_{d_*}$。由于 $p_d/p$ 在 $L^2(p)$ 内连续，这与 $e'(0)\to0$ 矛盾。由此得 (5)。整个中间段论证只比较共同高斯和它的平移，没有假设一般椭圆的旋转不变性。

## 真概率和反号

由 (2)–(5)，存在 $b_0(\mu)>1$、$r_0(\mu)$，对每个 $b\ge b_0(\mu)$，
$$
     \boxed{\quad
        \Phi_R(t)-\Phi_R(bt)\ge
             c_\mu\min\{\Phi_R(t),\,h-\Phi_R(bt)\}>0
                    \qquad(R\sqrt t\ge r_0,\ R\ge r_0).
     \quad}                                                        \tag{6}
$$
证明分三段。若 $t,bt$ 都在窄端，则由 (3) 及滑动红外，
$$
       \frac{h-\Phi_R(t)}{h-\Phi_R(bt)}
               \le C_\mu\,g_{r\sqrt b}^2/g_r^2\le C'_\mu b^{-1/2}.
$$
若都在宽端，则由 (2) 得 $\Phi_R(bt)/\Phi_R(t)\le C_\mu/b$。其余情形可先把窄端截点取小、宽端截点取大，使两端的 $\Phi_R$ 分别大于 $3h/4$、小于 $h/4$。一端在中段时，另一端随 $b$ 增大可一致逼近相应的端值，结合 (5) 即得。这里未证明 $b$ 任意接近一也成立。

沿任一实际切线 $X$，用[位置稿 (9)–(11)](pair.md)取极限。对于每个这样的 $b$，
$$
  \begin{aligned}
        \mathbb P^{\mu,b}_X(dt)&=
            \frac{\Phi_X(t)-\Phi_X(bt)}{h\log b}\,\frac{dt}{t},\\
        \mathbb P^{\mu,b}_X([t,\infty))
           &=\frac1{h\log b}\int_t^{bt}\Phi_X(s)\,\frac{ds}s .
  \end{aligned}                                                     \tag{7}
$$
它是全支撑、连续正密度的概率。在 $0<t\le1$ 的足够小一段，密度对 $d\log t$ 至多 $C_{\mu,b}t^{1/2}$，于 $t\to\infty$ 至多 $C_{\mu,b}/t$。由 (1)–(3) 及 $g_R^2/g_{R\sqrt t}^2\lesssim\sqrt t$ 即可。分子还等于
$$
        -\frac12\int_t^{bt}
                  [J_X(\mu,s)-J_X(\delta_0,s)]\,ds .
$$
所以这里每一档只需要有限热段的一对位置读数。所有分位点存在唯一，可用来选定半径。

这种平滑没有损失全场信息。若两枚切线对每张点表的 (7) 都相同，每张表可以任选一个相同的足够大 $b$，则 $\Phi_X(t)-\Phi_Y(t)$ 等于它在 $bt$ 的值。迭代到无穷得到零。用[位置稿的逐对反演](pair.md)得同一场射线。因此 C 失败时，在同一张等权点表、每个充分大的共同倍率下，有两条切线在两处固定热时间的 (7) 密度差严格反号。等权表可先由 (5) 的 Wasserstein 逼近选出，这里指[位置稿 (5)](pair.md)。每张表自己的倍率无需随两切线或格距改变。
