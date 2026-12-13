# 交叉核的尺度谱与两个角矩

Lacia。采用[复频率](sector.md)、[频率分离](ratio.md)、03 [正核 (1)][tail]、08 [径向表示 (1)–(2)][radial]和各自的候选输入。这一页取**伸缩不变概率** $\pi_*$。因只对两个剪切谱之一作一次积分，按 02 [剪切上盖][ward]有 $\int d\rho_{2,X}\,d\pi_*(X)=D\,dm$，$0<D<\infty$。$\pi$ 仍指圆周率。本文的平均只在这一概率存在时给出限制，不能把可能无穷的平衡测度直接归一。

## 尺度谱

写 $\mathbb E$ 为上述平均，$\pm$ 用于横频率同号或异号。定义
$$
     k_\pm(t)=4e^t\,\mathbb E K_X(\pm e^t,1),\qquad
     f_\pm(t)=e^t\,\mathbb E F_X(\pm e^t,1).
$$
两种函数都是实偶函数。$k_\pm$ 有 Fourier 表示
$$
 \begin{gathered}
      k_\pm(t)=\int e^{it\xi} b_\pm(\xi)\,d\xi,\qquad
      |b_-(\xi)|\le b_+(\xi),\qquad
      \int b_+(\xi)d\xi=1,\\
      b_\pm(\xi)=o(e^{-\pi|\xi|/2}),\qquad |\xi|\to\infty .          \tag{1}
 \end{gathered}
$$
最后的小量用 02 [无原子][atom]及[强振荡衰减的分部式 (3)][decay]，若删除此输入只得大 $O$。还有亚纯延拓到 $|\Im\xi|<1+\eta$，某个 $\eta>0$，两函数有相同的可能极部
$$
      b_\pm(\xi)-\frac{4(1+\mathbb E d_X(1))}{\pi(1+\xi^2)}
                         \quad\text{在上述带内全纯}.                \tag{2}
$$
确实 $K_{\sigma_{\log a}X}(ap,aq)=a^{-2}K_X(p,q)$，$F$ 同理。由同时反号、对称性与不变性得到偶性和正定矩阵核
$\left(\begin{smallmatrix}k_+&k_-\\k_-&k_+\end{smallmatrix}\right)(t-s)$。
由频率分离和[扇区 (4)](sector.md)，这两个对角及非对角系数在实轴有共同首项 $4(1+\mathbb E d_X(1))e^{-|t|}$，余项严格多一幂，故有 (2)。实轴正定性分别作用于两字符给非负谱密度，归一由 $k_+(0)=1$。还需证 (1) 末项。

## 角矩等式

在 08 真长度空间 $L^2(d\lambda;\mathcal N)$ 上用 $\gamma=\sqrt{\pi/2}$。将 $\Lambda=0$ 删除。记 $P(dy)$ 为不依赖 $\lambda$ 的无量纲位置概率算子值测度，$\mu(g)=P(g(\lambda y))$，故 $P(y)=0,\ P(y^2)=1$。$u_t(w),u_w(w)$ 是该稿的两个传递列，以下一律写为 $u_2,u_1$，分别对应三半阶及正弦核。$Z$ 在此表示中为 $\gamma u_2(1)/\lambda$。

令 $a\in\mathcal N$ 为[频率分离稿](ratio.md)的对偶代表 $\zeta$ 在这个表示中的常数值。说明这一步。$c$ 可取低质量平台与 $U$ 的归一配对的极限，故在直积分中可测。在每个 $L_l$ 上积分此泛函，费用至多 $C\sqrt l$，得到相容向量。伸缩 $V_R$ 作用为 $R^{-1/2}w(\lambda/R)$，而 $c(V_R w)=\sqrt R\,c(w)$，由 $U$ 的单位变换或低质量定义可见，故该代表在 $\lambda$ 平移对数坐标后不变，即常向量。特别由[单次取样 (2)](ratio.md)，在 $a$ 上 $P$ 的 $2+\epsilon$ 阶矩有限。

对 $0<\Re s<2$ 置
$$
   A(s)=\langle a,P(|y|^s)u_2(s+1)\rangle,\qquad
   B(s)=\langle a,P(\operatorname{sgn}y\,|y|^s)u_1(s+1)\rangle .
$$
内积右线性，保留 $J_w$ 的虚相位。则
$$
 \boxed{\qquad
    \int_{\mathbb R} e^{(1-s)t} f_\pm(t)\,dt
     =\frac{\pi\gamma}2
       \left(\frac{s+1}{s\sin(\pi s/2)} A(s)
                    \mp\frac{i}{\cos(\pi s/2)} B(s)\right).
 \qquad}                                                            \tag{3}
$$
$s=1$ 的奇项可去，因为 $P(y)=0$。于是
$$
 \begin{split}
   \frac{s+1}{s}A(s)&=\frac{3-s}{2-s}A(2-s),&
            B(s)&=-B(2-s),\\
   \langle a,u_2(1)\rangle&=0,&
   \mathbb E d_X(1)&=\frac{3\gamma}2\langle a,u_2(3)\rangle .          \tag{4}
 \end{split}
$$

证明 (3)。令 $h=e^t$。代入 $F$ 后 $h$ 的积分为
$$
 \int_0^\infty h^{-1-s}(1-e^{\pm ih\lambda y})\,dh
$$
在 $P$ 的作用下取值。先选 $0<\Re s<1$，值为 $-\Gamma(-s)(\mp i\lambda y)^s$，用衰减因子分部即可。绝对积分的上盖为 $C_s\lambda^{\Re s}P(|y|^{\Re s})$，对 $Z_1$ 的长度积分按[接触稿](contact.md)的二幂片有界。长度一侧有
$$
     \int_0^\infty \lambda^s Z_1(\lambda)\,d\lambda
        =\gamma\Gamma(s)\big((s+1)u_2(1+s)+s u_1(1+s)\big).
$$
确实 02 [零端稿 (3)][zero] 的两个参考输入为 $(r^{-1}+1)e^{-r}$ 和 $e^{-r}$。对任一参考输入 $g$，将其在长度 $l\lambda$ 伸缩后乘 $l^s$ 对 $dl$ 积分，得到 $\lambda^{-1-s}\int r^s g(r)\,dr$。在 $\lambda>\delta>0$ 先截参考变量到相同下端，正长度上的传递只读这部分。$l$ 小时在该段的二次范数至多 $C_\delta/l$，大时指数衰减，故可应用 08 径向稿 (1) 再去下端。两个角字符不同，$a$ 为反射偶。保留匹配项后用 $-\Gamma(-s)\Gamma(s)=\pi/(s\sin\pi s)$ 即得 (3)，再全纯延拓。对 $s$ 取 $2-s$ 得 (4) 首行。令 $s\downarrow0$，$P(|y|^s)$ 强趋一，由无原子，右侧 $A(2-s)$ 有界，故得正交。对 $s\uparrow2$ 提取两符号的平均极点，用 (1) 型频率分离即为 (4) 末式。

[tail]: ../../20261211-ising-c4-03-even-channel/ray/tail.md
[radial]: ../../20261211-ising-c4-08-even-spectrum/radial.md
[ward]: ../../20261211-ising-c4-02-entropy/balance/ward.md
[atom]: ../../20261211-ising-c4-02-entropy/infinite/atom.md
[decay]: ../../20261211-ising-c4-02-entropy/front/decay.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
## 谱的指数边缘

在 (3) 取 $s=1+i\xi$。传递列范数至多 $\sqrt D$，两个角矩乘子均压在 $P(|y|)\le1$ 下，故
$$
       |\widehat f_+(\xi)|+|\widehat f_-(\xi)|
                                =O(e^{-\pi|\xi|/2}).
$$
Fourier 取 $e^{-it\xi}$ 无前系数。要省到小量，只需两枚乘子作用在固定 $a$ 上强趋零。下面仅用固定波，直接给对数相位的一次分部。

取 $\mu$ 位置概率的两次独立取样 $x_1,x_2$，波向量固定。对支离坐标轴的光滑紧窗 $h$，令
$$
      f_\xi(x_1,x_2)=
          h(x_1,x_2)\exp(i\xi(\log|x_1|-\log|x_2|))/(i\xi).
$$
此处给乘子取样用实际 $x$ 坐标。先对固定 $g$ 用 02 [分部式 (3)–(4)][decay]，得到
$$
 \mathbb E_{\rm wave}
   \int \sum_j\partial_j f_\xi\,(g'(x_j)-\mu(g'))\,d\mu^{\otimes2}
                                  \longrightarrow0 .
$$
确实取固定的 $M^2$ 图向量，两次取样乘子作用在其上普通范数趋零，$M$ 图范数由共同一阶界有界，故在该图弱趋零。上式的乘子在固定 $g$ 下统一有界，稠密延拓到任一固定普通波。下取波为 $\mathbf1_{1<\lambda<2}a$。为保留一个非零主项，在第一位置附近取 $g'=x$，在第二位置附近取零，并缩小第一处支撑。

取互不重叠的网格小段长 $\delta$，先只在 $x_1$ 分片，以光滑非负分割 $h_i$，支撑扩至三倍本段，重叠有界。对每片选 $g_i'=x$ 于该片，离开五倍段即为零，可让 $|g_i'|\le C_h$，在余下边带补积分零。对 $h_i h$ 用上式，第一主项求和正是所需振荡积分。第二主项的绝对误差由 $|x_1-x_2|\le C\delta$ 的同概率双抽质量控制，$\mu(g_i')$ 两项求和亦由同样窄带质量控制，只须把第二次抽样换为第三次。先固定分割取极限，窗导数项消失，再取 $\delta\to0$，无原子给结论。固定紧集上的连续振幅可一致逼近。取两枚相反的 $|x_j|$ 加权相位及可选符号，去掉远端和近零截断由 $\mu(x^2)\le4$。两次抽样等于单乘子范数平方。$y=x/\lambda$ 时相位中的公共因子抵消，权只多一个有界长度因子。故 $P(|y|^{1+i\xi})a$ 与 $P(\operatorname{sgn}y\,|y|^{1+i\xi})a$ 均强趋零。由此 (3) 的指数边缘为小量。

最后由定义
$$
 \begin{aligned}
 k_+&=\operatorname{sech}^2(t/2)+4f_+-4\operatorname{sech}^2(t/2) f_+,\\
 k_-&=4 f_-+4(f_-(t)-f_-(0))\operatorname{csch}^2(t/2).
 \end{aligned}
$$
首行乘子在 $|\Im t|<\pi$ 全纯，故 Fourier 卷积保持小量。第二行用偶性，最后一项除四的变换为
$$
    -\frac{4\pi}{2\pi}\int
            \widehat f_-(v)\,[H(\xi-v)-H(\xi)]\,dv,\qquad
                         H(t)=t\coth(\pi t).
$$
可将 $\operatorname{csch}^2(t/2)$ 展为 $4\sum_{n\ge1} n e^{-n|t|}$ 后对 $\cos(vt)-1$ 积分，或直接用留数。因 $\widehat f_-$ 偶，$\xi>0$ 时可把 $H(t)$ 换成 $H(t)-t$。该函数在正轴是 $O((1+t)e^{-2\pi t})$，在负轴至多一次。故卷积仍为 $o(e^{-\pi\xi/2})$，负轴用偶性。得 (1)。

因此[扇区 (1)](sector.md)对应的单参数 Gram 向量在 $|\Im t|<\pi/4$ 有全纯延拓，且靠近两岸的范数平方为 $o((\pi/4-|\Im t|)^{-1})$。取两字符正密度 $(b_+\pm b_-)/2$ 的平方根分别乘 $e^{it\xi}$ 即可。这是概率平均后的结论。未推出真实 $Z_p$ 在带外的极限，也未从式 (4) 的正交推出 $u_2(1)=0$。
