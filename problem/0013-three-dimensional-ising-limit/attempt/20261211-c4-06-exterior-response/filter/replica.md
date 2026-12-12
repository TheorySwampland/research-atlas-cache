# 独立副本总和的附加报告

[对数系数 (1)](trace.md) 中的 $\mathcal T_t(s)$ 可以在同一条实际切线上用多份独立样本的报告读出。极限次序是先固定有限个附加坐标，先送副本数趋无穷，再送原报告盒趋全空间，随后才加密并扩大附加观测。$s,t$ 始终固定为正数。证明不需要为副本相互耦合的模型假定屏蔽。最后的强度一致上界待证。

## 有限维计算

先给出概率引理。$Z\in\mathbb R^m$ 是所关心的信号，$Y$ 是已经给出的任意报告，$a$ 是有界实变量。假定 $Ea=0$，$(Z,Y)$ 与 $(-Z,-Y)$ 同律。令

$$
       \mu=E[Z\mid Y],\qquad \xi=Z-\mu,\qquad
       C=E[\xi\xi^\top\mid Y],\qquad B=EC .
$$

要求 $E|Z|^4<\infty$，且有固定常数 $A$ 使
$E[e^{u\cdot \xi}\mid Y]\le e^{A |u|^2}$ 对所有实 $u$ 几乎处处成立。对 $N$ 份独立的 $(Z_i,Y_i,a_i)$，令

$$
     A_N=\sum_i a_i,\qquad R=W+\sqrt{s/N}\sum_i Z_i ,
$$

$W$ 为独立标准高斯向量。记 $p_N(\cdot\mid\mathbf Y)$ 为给出全部 $Y_i$ 后 $R$ 关于标准高斯的密度。则对固定 $m,s$，

$$
 \boxed{\displaystyle
 \lim_{N\to\infty} E[A_N\log p_N(R\mid\mathbf Y)]
      =\frac s2 E[a|Z|^2]
        -\frac s2 \operatorname{tr}
            \big((I+sB)^{-1}E[a\,\xi\xi^\top]\big).} \tag{1}
$$

有号和 $A_N$ 的二次范数是 $O(\sqrt N)$，故通常的条件中心极限定理本身不足以证明 (1)。

### 相对于随机协方差的高斯近似

给定 $\mathbf Y$，令

$$
 \begin{aligned}
 r &=R-\sqrt{s/N}\sum_i\mu_i,\qquad
 \Sigma_N=I+\frac sN\sum_i C_i,\qquad \Sigma=I+sB,\\
 T_N&=\frac1N\sum_i E[\xi_i^{\otimes3}\mid Y_i].
 \end{aligned}
$$

$q_N$ 为 $r$ 的条件 Lebesgue 密度，$\varphi_{\Sigma_N}$ 为零均值、协方差 $\Sigma_N$ 的高斯密度。逐份的条件三阶矩在 $Y_i$ 变号下为奇，其无条件均值零。由独立性及条件矩上盖，$\|T_N\|_2=O(N^{-1/2})$。下面证明

$$
 \left\|\log\frac{q_N(r)}{\varphi_{\Sigma_N}(r)}\right\|_2
                    =O\big(N^{-1}(1+\log N)^2\big). \tag{2}
$$

条件次高斯界给 $I\le\Sigma_N\le (1+2s A)I$，$r$ 在各份条件下有共同的次高斯尾。将 $W$ 的密度卷积后用 Jensen，

$$
  (2\pi)^{-m/2}\exp(-|x|^2/2-sAm)
           \le q_N(x)\le (2\pi)^{-m/2}.
$$

故对数差绝对值至多 $C(1+|x|^2)$。只须在 $|x|\le D\sqrt{\log N}$ 比较，$D$ 足够大时其余部分的二次范数为 $O(N^{-2})$。

写 $\lambda=\Sigma_N^{-1}x$，$\mathcal M(w)=E[e^{w\cdot r}\mid\mathbf Y]$。对乘上 $e^{\lambda\cdot r}$ 的密度作 Fourier 反演，得

$$
 e^{\lambda\cdot x} q_N(x)=
       \int e^{-iu\cdot x}\mathcal M(\lambda+iu)\frac{du}{(2\pi)^m}.
$$

积分绝对收敛，因为白噪给
$|\mathcal M(\lambda+iu)|\le\exp(C|\lambda|^2-|u|^2/2)$。高斯项有同样估计，故 $|u|>D'\sqrt{\log N}$ 的尾可任意小于 $N^{-2}$，先固定 $D$ 再取 $D'$。在其余部分取 $w=\lambda+iu$，有

$$
 \log\mathcal M(w)=\tfrac12 w^\top\Sigma_N w
       +\frac{s^{3/2}}{6\sqrt N}T_N(w,w,w)
       + O(N^{-1}|w|^4).
$$

这里的对数由每一因子在零点附近的分支相加。条件次高斯上界给每一 $\xi_i$ 的矩母函数及前四导数在固定复小球上的一致上盖，取更小半径可保证距一小于 $1/2$。对 $\sqrt{s/N}\,w$ 分别展开即可。后二项绝对值和一致趋零。提取高斯因子，余项对密度的相对误差不超过

$$
 C\big(N^{-1/2}(1+\log N)^{3/2}|T_N|
                 +N^{-1}(1+\log N)^2\big).
$$

确实 $e^{\lambda\cdot x}\varphi_{\Sigma_N}(x)$ 正好等于
$(2\pi)^{-m/2}(\det\Sigma_N)^{-1/2}\exp(\lambda^\top\Sigma_N\lambda/2)$，高斯因子的绝对值积分给同一量。故相对误差可直接取对数，结合 $T_N$ 的二次上界即得 (2)。

### 取有号期望

按 (2) 和 $\|A_N\|_2=O(\sqrt N)$，在 (1) 左边可以将对数替换成

$$
    \frac12|R|^2-\frac12\log\det\Sigma_N
                         -\frac12 r^\top\Sigma_N^{-1}r .
$$

第一项按中心性及独立性正好给 $s E[a|Z|^2]/2$。第二项在 $\Sigma$ 处作一次展开，余项的二次范数至多 $C\|\Sigma_N-\Sigma\|_4^2=O(N^{-1})$，用各矩阵元独立样本均值的四阶矩展开即可。故其极限为
$-\frac{s}{2}\operatorname{tr}(\Sigma^{-1}E[a C])$。

对第三项，给定 $\mathbf Y$ 后取期望，$A_N$ 的条件均值部分只乘 $m$，在全期望中为零。其余只留下同一份信号的两条腿，给出

$$
 -\frac s{2N}\sum_i E\operatorname{tr}
 \left(\Sigma_N^{-1} E\left[(a_i-E[a_i\mid Y_i])
                          \xi_i\xi_i^\top\mid Y_i\right]\right).
$$

$\Sigma_N^{-1}$ 以二次均值收敛到 $\Sigma^{-1}$，各条件矩有共同上盖。合并第二项即得 (1)。保留第三项很重要，若只按 $\mathbf Y$ 的有号边际计算，所得是 $E[a C]$，通常与 $E[a\,\xi\xi^\top]$ 不同。

## 磁切线上的应用

采用[对数行列式响应](trace.md)的前提。固定中心立方 $D$ 和 $m$ 枚支撑在 $D$ 内的光滑实正交归一窗 $f_j$，记 $P$ 是其张成空间的 $L^2$ 投影。$Z=(X(f_j))_j$，$Y$ 取半宽 $L$ 的大盒内真报告 $W_0+\sqrt t X$，$D$ 深在该盒内。$a$ 取 $H$ 对大盒所有读数的外壳代表，支撑距大盒至少 $L$，$\|a\|_\infty=O_H(L^3)$。$E[A_N\cdot]$ 正是各副本依次作用 $H$ 后求和，其余副本按真律积分。

此时 (1) 的条件次高斯前提成立。原格给定报告后是带实场的铁磁模型，再沿任意线性窗 $u\cdot Z$ 施加实场。对数矩母函数的二阶导数由原零场二点按窗绝对值积分上盖，至多 $C_{\mathbf f}|u|^2$，用[后验核](../information/kernel.md) 同一实场比较。积分两次给中心化次高斯界。格极限可先在固定有限域的白噪参照下传递密度及带磁插入的分子，见[外插入复核 (1)–(2)](../audit/chain.md)。给定报告后的矩母函数可用 $e^{u\cdot Z}$ 的多项式逼近传递，因为原场有任意固定指数矩且格上同样一致。对有理 $u$ 同时取几乎处处极限后由凸性延伸。该论证中 $\|a\|_\infty$ 只须在固定 $L$ 有限。

令 $B_{t,D},V_{t,D},h_D$ 表示各卷积核压缩至 $L^2(D)$ 的积分算子。用矩阵记号 $PBP$ 时，行列式或迹只取在 $P$ 的像上。先令 $N\to\infty$，再令 $L\to\infty$，(1) 右侧给

$$
    \frac{s}{2}\operatorname{tr}(P h_D P)
     -\frac{s}{2}\operatorname{tr}
         \big((I+sP B_{t,D}P)^{-1}P V_{t,D}P\big). \tag{3}
$$

确实 $B$ 趋于普通压缩协方差。给定报告后 $a$ 和固定窗的 $\xi\xi^\top$ 的条件协方差期望趋零，因[完整壳](../information/input.md#完整观测壳)的相对密度误差有任意幂衰减，外权至多 $O_H(L^3)$，窗有共同四阶矩。故 $E[a\,\xi\xi^\top]-E[a C]\to0$，后者由有号后验核的定义趋于压缩的 $V_t$。未给出弱报告之前的项 $E[a|Z|^2]$ 则直接由 $h$ 计算。

## 加密与每单位体积的值

取光滑紧支实正交基的前 $m$ 项，先固定 $D$ 而令 $m\to\infty$。$V_{t,D}$ 是迹类，因为 $\widehat V_t\in L^1$，见[高频余项 (3)](trace.md)。在 $D$ 内把核写成 $e^{ik\cdot x}$ 的秩一算子按 $\widehat V_t(k)dk_*$ 叠加，每一算子的迹范数为 $|D|$。$h_D$ 可用等于一于 $D-D$ 的光滑紧支截断处理，[穿孔变换 (4)](trace.md) 给同样结论。因此两迹分别等于 $|D|V_t(0)$ 和 $|D|h(0)$，均为零。$B_{t,D}$ 有界非负，压缩的预解在全空间以补空间上恒等延拓后强收敛，且范数不超过一。用迹类逼近，(3) 于是趋于

$$
           -\frac s2 \operatorname{tr}
                     \big((I+sB_{t,D})^{-1}V_{t,D}\big). \tag{4}
$$

最后用 $D$ 体积除 (4)，令立方边长趋于无穷。对每个非负整数 $j$，

$$
   \frac{1}{|D|}\operatorname{tr}(B_{t,D}^j V_{t,D})
                 \longrightarrow \int \widehat B_t(k)^j
                                          \widehat V_t(k)\,dk_* .
$$

用 $V_{t,D}$ 的秩一叠加展开。对一枚平面波，压缩卷积迭代的归一配对是各次位移的 $\prod_i B_t(v_i)$ 乘相应相位，再乘立方与累积位移平移后的各立方之交占原立方的比例。此比例介于零一之间，对任一固定有限组位移趋一。由 $B_t\in L^1$ 得结论，$j=0$ 亦成立。在 $[0,\|B_t\|_1]$ 一致用多项式逼近 $x\mapsto (1+s x)^{-1}$，误差乘 $|D|^{-1}\|V_{t,D}\|_1$ 有与 $D$ 无关的上盖，后一个范数指迹范数。故极限恰为[对数系数 (1)](trace.md) 中的 $\mathcal T_t(s)$。

## 尚缺的估计

这给出一份用真先验和普通高斯报告读取 $c_H$ 的办法。最外层才让 $s/t$ 增大。需要证明新增报告的单位体积有号对数似然比 $\log(s/t)$ 小，或者找到独立机制禁止[对数项](trace.md)。[单先验体积界](../information/volume.md) 涉及逐点独立的白噪声报告，此处附加通道把各副本耦合，且先取副本无穷多。即使每个固定副本数有上界，其常数对副本数的依赖也需要分析。本文没有互换这两重极限。
