# 从复高度包络回到正壁上的实时间首奇点

## 1　两个读法几乎处处一致

接[实高度单调性 (1)–(4)](fwcone.md)及其候选输入。以下为纸面候选。固定一枚实际磁切线。记
$$
       P_t(w)=H_t((w,0)),\qquad
       L_X(t)=\sup\{l>0:P_t\text{ 在 }|\Im w|<l
                                     \text{ 有全纯延拓}\}.
$$
这里 $t>0$ 为真实高度，$w$ 是第一水平坐标。正负实时间两侧只在虚轴有可能不相接，见[复高度第 3 节](eheight.md)。于是 $L_X(t)$ 取有限值时，$\pm i L_X(t)$ 均为真奇点。有
$$
 \boxed{\begin{aligned}
 L_X(t)&=\liminf_{k\to\infty}-k^{-1}\log|h_X(t,k)|\ge V_X(t),\\
 L_X(t)&=V_X(t)\quad\text{在 Lebesgue 几乎所有 }t>0,\\
 V_X(t)&=\lim_{\epsilon\downarrow0}
               \inf_{|s-t|<\epsilon}L_X(s)\quad\text{对每个 }t>0 .
 \end{aligned}}                                                     \tag{1}
$$
不预设水平 Fourier 非负。还需要以下联合版本。若 $T\in\mathbb R,\ |T|<V_X(t)$，则 $P_z(w)$ 在 $(z,w)=(t,iT)$ 邻域联合全纯，并接上两侧延拓。这里 $z$ 为复高度。

证明第一行。任意 $0<l<L_X(t)$，在 Fourier 积分中把 $x_1$ 下移 $il$。保持壁内转动，径向延拓取
$$
       P_t\left(\sqrt{(x_1-ia)^2+x_2^2}\right),\qquad 0\le a\le l .
$$
根的虚部绝对值至多 $a$，大 $|x|$ 时实部绝对值至少 $|x|/2$，零处用偶性。谱上盖 $C|\Re w|^{-3} g_X(|\Re w|)$ 给可积尾。故 $|h_X(t,k)|\le C_{t,l}e^{-lk}$。反向用二维 Fourier 反演。若 $|T|<V_X(t)$，由正则化定义，在 $z$ 的一个邻域中有
$$
               |h_X(z,k)|\le e^{-(|T|+\epsilon)k}
                          \quad\text{对所有充分大的实 }k .
$$
小波数侧由[联合延拓第 2 节](fwcone.md)的固定实波数估计，选择 $d=c\min(\Re z,1/k)$，在紧高度上一致有界。于是同一 Fourier 积分给联合的延拓。实高度下由定义有第一行的不等号。

## 2　为什么正则化只在零测集上可能降低距离

在正实轴上任取紧区间 $I$，固定整数 $n$。记 $u_k(z)=k^{-1}\log|h_X(z,k)|$。要证
$$
          \sup_{k\ge n}u_k(t)
                 =\left(\sup_{k\ge n}u_k\right)^*(t)
                        \qquad\text{几乎处处于 }I .                \tag{2}
$$
实波数取可数稠密表足够。对每个 $t>0$，函数 $k\mapsto h_X(t,k)$ 在右半平面全纯，且在 $0+$ 的极限为 $-m'(t)>0$。故任意尾部都有一枚实波数使其非零。可把有限个波数排在表首，使其 $u_k$ 最大值在 $I$ 的复邻域有共同下界。依次取前 $j$ 项最大值得到递增次调和函数 $U_j$，在稍小邻域有共同上下盖。

给出实迹极限的细节。按平面支配收敛，$U_j$ 在局部一次中趋于右侧的次调和代表 $U$。确实分布 Laplace 保持非负，取圆盘均值的极限给次调和代表。它逐点支配所有 $U_j$，又不大于上正则化，故恰为 $U$。在一个更小圆盘，用紧支非负光滑函数 $\chi$，在盘邻域为一。令 $\nu_j=\Delta U_j/(2\pi)$。则 $\chi\nu_j$ 质量有共同上盖且弱收敛到 $\chi\Delta U/(2\pi)$。在此盘中
$$
          U_j(z)=h_j(z)+\int\log|z-w|\,\chi(w)d\nu_j(w)
$$
其中 $h_j$ 调和。势在分布意义下收敛，所以调和余项局部一致收敛，可用小光滑径向窗的平均值公式。在每一实子段，势也在一次范数内收敛。把对数自下截在 $\log\delta$，截断后由弱收敛及连续性，损失的实轴一次范数至多
$$
        \sup_w\int_{|t-w|<\delta}\log(\delta/|t-w|)\,dt
                         \ \cdot\sup_j\|\chi\nu_j\|\le C\delta .
$$
故 $U_j$ 在实轴局部一次趋于 $U$ 的实迹，这就证明 (2)。

对全部整数 $n$ 同时使用 (2)，令 $n\to\infty$ 得 (1) 次行。由[实高度稿 (1)](fwcone.md)，$V_X(t)$ 连续，于是末行成立。这个论证没有给每个特殊高度的非消去性。

## 3　实高度测量与半圆测量

暂只用本页前提，令 $\mathcal P$ 为[伸缩量 (1)](edirection.md)的半圆量。有
$$
      \lim_{t\to0+}V_X(t)/t=\lim_{t\to0+}\mathcal P(X[t]),\qquad
      \lim_{t\to\infty}V_X(t)/t=\lim_{t\to\infty}\mathcal P(X[t]).
                                                                    \tag{3}
$$
确实将[伸缩量 (4)](edirection.md)的正表示代入
$\int_1^2 V_X(t x)/(t x)\,dx$。线性项照旧为 $a_X$。边界测度项由 $|y|^{-2}$ 支配，$t$ 趋零和无穷时分别取该权和零。Green 项为
$$
       \int_1^2\frac{1}{2tx}
              \log\left(1+\frac{4tx\Re w}{|tx-w|^2}\right)\,dx
                 \le C\,\frac{\Re w}{\max(t,|w|)^2}.
$$
当 $|w|$ 与 $t$ 不可比或实部很小时用 $\log(1+b)\le b$。剩余情况换尺度后对数奇性在实段有统一积分上盖。逐点极限分别是 $2\Re w/|w|^2$ 和零。各支配都由[伸缩量 (2)](edirection.md)的总降幅可积。实轴比值两端已有极限，故给 (3)。特别一项全程恒定当且仅当另一项全程恒定。

[后篇](fwedge.md)将用局域性证明这些量在真实模型上永远取最小值。
