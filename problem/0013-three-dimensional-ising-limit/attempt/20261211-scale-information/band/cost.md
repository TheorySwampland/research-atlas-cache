# 有限枚磁窗的熵与最优平方误差首项

ising-04，Lacia。取两条同探针归一实际切线 $X,Y$。沿用 [平板窗 (1)](packet.md) 与 [密度展开 (1)–(3)](edge.md) 的题定模型及上游前提。$\mu_{Z,\epsilon}$ 表 $Y_{Z,\epsilon}\in\mathbb R^d$ 的概率律，$T_Z$ 是 [密度展开 (2)](edge.md) 中的四阶系数张量，$\|\cdot\|$ 取全部有序指标的平方和范数。令 $\gamma=\gamma_d$。固定 $d$、频率和横向窗，$\epsilon\downarrow0$ 时
$$
 \boxed{\begin{aligned}
    H(\mu_{Z,\epsilon}\mid\gamma)
       &=\frac{\epsilon^2}{2\cdot4!}\|T_Z\|^2+o(\epsilon^2),\\
    W_2^2(\mu_{X,\epsilon},\mu_{Y,\epsilon})
       &=\frac{\epsilon^2}{4\cdot4!}\|T_X-T_Y\|^2+o(\epsilon^2).
 \end{aligned}}                                                     \tag{1}
$$
同样允许 $Y$ 是尚未施加窄带滤波的标准化白场，此时 $T_Y=0$、$\mu_{Y,\epsilon}=\gamma$。首式用自然对数。第二式优化所有 $\mathbb R^d$ 中的耦合。**不要求平稳耦合，不能将其直接乘以频带体积作平稳误差上盖。**

若低阶系数相等，真实低阶累积量在离中心平面的变化也会进入更高精度的误差。以下给出的分辨式保留这些项。记两份实际累积量之差为 $\Delta\Gamma_{r,\epsilon}$。对任意固定正整数 $L$，有
$$
 \begin{aligned}
    D_\epsilon^2
        &=\sum_{\substack{4\le r\le 2L+2\\r\ \mathrm{even}}}
                          \frac{\|\Delta\Gamma_{r,\epsilon}\|^2}{r\,r!},\\
    W_2(\mu_{X,\epsilon},\mu_{Y,\epsilon})
        &= D_\epsilon +o(D_\epsilon+\epsilon^L).                    \tag{2}
 \end{aligned}
$$
特别地，不能把 $\epsilon^2$ 的误差一概算在六阶张量上。

## 尾部与高斯参考

$R=\sqrt{A\log(1/\epsilon)}$，取固定 $A$ 充分大。次高斯给 $|x|\ge R$ 上的概率及任意指定有限阶绝对矩小于 $O(\epsilon^{4L+8})$，对 $\gamma$ 亦然。取光滑截断 $0\le\chi_R\le1$，在半径 $R$ 内为一、$2R$ 外为零。若 $p_{Z,\epsilon}$ 是密度，令
$$
       u_Z=\chi_R(p_{Z,\epsilon}/\gamma-1)+c_Z b,\qquad
                         \int u_Z\,d\gamma=0,
$$
$b$ 为固定光滑紧支、$\int b\,d\gamma=1$ 的函数。故 $c_Z=O(\epsilon^{4L+8})$。在 $2R$ 内，按 [Edgeworth 展开 (1)](edge.md) 取远高于 $2A+2L+10$ 的固定阶数后再除以 $\gamma$。于是 $\|u_Z\|_\infty=o(1)$ 且在 $L^2(\gamma)$ 中
$$
                  u_Z=\sum_{l=1}^L Q^Z_{l,\epsilon}
                                      +O_L(\epsilon^{L+1}).         \tag{3}
$$
为证，有限项多项式的 $L^2(\gamma)$ 界按各自系数的阶计算，去掉 $\chi_R$ 用多项式的高斯尾即可；增加 $A$ 时可再提升展开阶数。$\nu_Z=(1+u_Z)\gamma$ 为概率，与 $\mu_{Z,\epsilon}$ 可把共同密度部分完全相同地耦合，其余部分独立补齐。由两份差密度的带权一次积分，
$$
                    W_2(\nu_Z,\mu_{Z,\epsilon})
                                   =O(\epsilon^{2L+4}).
$$

在 $R$ 外，$p_{Z,\epsilon}\log(p_{Z,\epsilon}/\gamma)$ 的负部至多 $\gamma/e$，正部由密度的一致上盖至多为 $C(1+|x|^2)p_{Z,\epsilon}$。对 $\nu_Z$ 的尾亦可忽略。内区密度比一致趋一，平衡项 $c_Z b$ 只改动高阶误差。因此
$$
         H(\mu_{Z,\epsilon}\mid\gamma)
                    =\tfrac12\int u_Z^2\,d\gamma+o(\epsilon^2).
$$
由 (3)、[首阶 (2)](edge.md) 与 Hermite 正交性得 (1) 第一行。正交性的常数可由
$E_\gamma e^{s\cdot x-|s|^2/2}e^{t\cdot x-|t|^2/2}=e^{s\cdot t}$ 比较系数，对对称 $m$ 阶张量 $T$ 有 $\|T:\mathsf H_m\|_{L^2(\gamma)}^2=m!\|T\|^2$。

## 两份密度之差

写
$$
             w=u_X-u_Y,\qquad
             P_\epsilon=
                \sum_{\substack{4\le r\le 2L+2\\r\ \mathrm{even}}}
                     \frac{\Delta\Gamma_{r,\epsilon}:\mathsf H_r}{r!}.
$$
从 (3) 的每个含多个累积量的乘积作逐因子替换，至少还有一枚 $O(\epsilon)$ 的原累积量。因此
$$
                 \|w-P_\epsilon\|_{L^2(\gamma)}
                     \le C_L(\epsilon D_\epsilon+\epsilon^{L+1}).   \tag{4}
$$
$w,P_\epsilon$ 都居中。令 $\mathcal A=-\Delta+x\cdot\nabla$，在居中高斯二次空间中取逆。由 Hermite 的各阶特征值 $r$，
$$
     \|\nabla\mathcal A^{-1}P_\epsilon\|_{L^2(\gamma)}=D_\epsilon,
     \qquad
     \|\nabla\mathcal A^{-1}v\|_{L^2(\gamma)}\le\|v\|_{L^2(\gamma)} .
                                                                    \tag{5}
$$
这些式子先对多项式分部积分。Hermite 张成稠密，因为与全部多项式正交的 $L^2(\gamma)$ 函数乘高斯后有整的 Fourier 变换，在零的全部导数为零。$w$ 光滑紧支，可用显式公式
$$
       \mathcal A^{-1} w(x)=\int_0^\infty
          E_\gamma\,w(e^{-s}x+\sqrt{1-e^{-2s}}\,G)\,ds
$$
取版本，$G$ 是标准高斯。由居中及有界导数，积分逐点收敛，正阶导数有界。对 $s$ 求导用高斯分部得到 $\mathcal A\mathcal A^{-1}w=w$，并与 (5) 的逆相同。

## 上下两侧的输运

沿 $0\le t\le1$ 取密度 $\gamma(1+u_Y+tw)$ 和速度
$$
            v_t=\frac{\nabla\mathcal A^{-1}w}{1+u_Y+tw}.
$$
分母一致趋一。每个固定 $\epsilon$ 下速度和空间一阶导数有界。上述逆方程给连续性方程，故速度的常微分方程流从 $\nu_Y$ 送至 $\nu_X$；可沿流微分密度乘 Jacobian 直接验证。用路径 Cauchy、(4)–(5) 得
$$
            W_2(\nu_Y,\nu_X)
             \le (1+o(1))
                    \|\nabla\mathcal A^{-1}w\|_{L^2(\gamma)}
             \le D_\epsilon+o(D_\epsilon+\epsilon^L).
$$

反向取任一列 $\epsilon\downarrow0$，再抽取使 $P_\epsilon/(D_\epsilon+\epsilon^L)$ 趋于固定的有限阶 Hermite 多项式 $P$。这由有限维和 (5) 可行。对任何光滑紧支 $g$，任意近最优耦合上的一次 Taylor 公式有
$$
        \left|\int g w\,d\gamma\right|\le
             \|\nabla g\|_{L^2(\nu_Y)} W_2(\nu_Y,\nu_X)
                        +\tfrac12\|\nabla^2g\|_\infty W_2(\nu_Y,\nu_X)^2.
$$
除以 $D_\epsilon+\epsilon^L$ 后取下极限，(4) 与上盖使右端二次项消失，得到下极限至少 $|\int gP\,d\gamma|/\|\nabla g\|_{L^2(\gamma)}$。让 $g$ 为 $\mathcal A^{-1}P$ 的光滑大盒截断，得到 (5) 的极限值。若 $P=0$ 下盖直接成立。故 (2) 在每列均成立。取 $L=1$ 及 [磁窗 (2)](packet.md) 就有 (1) 第二行。

## 有限维的跨尺度门槛

对任一非等律切线对，按 [单窗识别 (5)](packet.md) 存在一枚固定单位横向窗和一个固定偶数 $n\ge4$，使该单实窗的两层 $W_2$ 至少为 $c\epsilon^{n/2-1}$ 于充分小 $\epsilon$。该下盖也可直接比较 $n$ 次累积量，利用两份边际固定阶矩一致有界。这与平稳耦合的积分亏损相差一份带宽和平方，见 [固定平面对原格的判别](criterion.md)。反向在任一预定的固定有限维窗组上，(1) 精确消掉了两层共有的四阶项，仍未说明该四阶项在所有实际切线间必定相同。
