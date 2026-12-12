# 指数补偿后的迹波与第一到达

ising-03，Lacia。2026-12-12 UTC。固定[带角标记的迹列](residual.md)中的实际临界模型与候选前提，允许伸缩不变测度总量、整锥模期望为无穷。还用 02 [支撑与余项](../20261211-ising-c4-02-entropy/balance/cone.md)和 07 [三半阶输入](../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)。本页把高频极限读成正实迹波的指数首项。对应剪切波的指数补偿上盖和二幂段能量已见 06 [单磁零长度稿 (3)–(6)](../20261211-c4-06-exterior-response/recovery/front.md)，此处不使用任何单磁零长度假设。

## 结论

用 $\Lambda=\lambda$ 的正长度坐标，$J_\ell^*J_\ell=A_* I$。对 $\Re p>0$ 定义
$$
 \begin{aligned}
       L_p&=J_\ell\frac{M^2}{M^2+p^2}
            =\sqrt{\frac\pi2}J_\ell\mathcal H
                          [(\ell^{-1}+p)e^{-p\ell}],\\
      \mathcal A(p\lambda)&=
            \sqrt{\frac{2}{\pi A_*}}\,p^{-1} e^{p\lambda}L_p(\lambda).
 \end{aligned}
$$
第一行仅在正长度带上取稳定版本。$\mathcal H$ 是三半阶 Hankel 变换。公式用 [02 接触式 (3)](../20261211-ising-c4-02-entropy/contact.md)同一运算的迹列版本。先取实 $p>0$，再按固定带上的全纯性延拓。伸缩给第二行的单变量表示，下文给出全纯代表。

令 $a(s)=m(is)$，即 $\Re s>0$ 时的归一长度传递。则对每个闭内角 $\Re s\ge\epsilon|s|$，在 $|s|\to\infty$ 时
$$
 \boxed{\quad
    \mathcal A(s)= a(s)+\frac{a(s)}s-\frac12a'(s)
                              -\frac s2 a''(s)+O_\epsilon(|s|^{-2}).
   \quad}                                                          \tag{1}
$$
特别 $\mathcal A(s)-a(s)=O_\epsilon(1/|s|)$。令 $\rho$ 和 $B$ 如[带角标记稿 (1)](residual.md)，
$$
 \boxed{\quad
  \lim_{R\to\infty}
     \langle \mathcal A(Rp),B(\nu)\mathcal A(Rq)\rangle
    =\int e^{-\pi t} \overline{p^{it}}q^{it}B(\sigma)\,\rho(dt,d\sigma)
      \qquad(\Re p,\Re q>0).
   \quad}                                                          \tag{2}
$$
角标记即真长度归一的内部位置概率。令 $\chi=\int e^{-\pi t}d\rho$，则
$$
 \boxed{\quad
     \lim_{R\to\infty}\frac{4}{\pi A_*}e^{2R}
                        \|\mathbf1_{\Lambda>R} L_1\|^2=\chi<1 .
   \quad}                                                          \tag{3}
$$
因此若 C 失败并采用回归反证，(3) 的尾部不可能有任一列饱和。$\chi=0$ 恰表示整锥标准部分对迹列全无分量。式 (3) 比较的是给定测度的整体平方范数，未把极限逐纤维化。

## 传递核

把长度波乘以长度平方根后取对数。归一算子 $A_*^{-1/2}J_\ell\mathcal H$ 在正长度部分以有界向量值 Fourier 乘子 $m$ 实现，源的未来值决定当前输出，见 02 [乘子 (1)](../20261211-ising-c4-02-entropy/loss/symbol.md)。因而存在支撑在 $t\ge0$ 的分布 $h$，使对数输入 $f$ 的输出写成
$$
       \langle h(t), f(x+t)\rangle,\qquad
                  m(\xi)=\langle h(t),e^{i\xi t}\rangle .
$$
这里分布括号对测试线性。对光滑迅降测试的向量范数由其 Fourier $L^1$ 范数除以 $2\pi$ 控制。因此只须在 $t\ge0$ 指明测试，用光滑迅降延拓读出。特别 $\langle h,e^{-s t}\rangle=a(s)$，可在幂输入上用正长度带的支撑截断验证，或把核先在 Fourier 侧与上半平面 Poisson 核作卷积。由参考输入精确得到
$$
   \mathcal A(s)=\left\langle h(t), e^{t/2}
           (1+e^{-t}/s)\exp[-s(e^t-1)]\right\rangle .
                                                                    \tag{4}
$$
对任一紧正长度带，先把更短的一段光滑截去再用上述卷积，输出在该带为光滑函数。$s$ 在右半平面紧片上可以用同一左侧延拓截断，得全纯性。

## 展开与读数

在 (4) 的测试中扣掉
$$
                 e^{-st}(1+s^{-1}+t/2-s t^2/2).
$$
令 $u=|s|t$，把差乘以一个在 $u\ge-1$ 为一、$u\le-2$ 为零的光滑窗。差与其一阶 $u$ 导数的 $L^2(du)$ 范数均为 $O_\epsilon(|s|^{-2})$。具体在 $u\ge0$ 把 $t=u/|s|$ 代入，写 $\zeta=s/|s|$，对
$$
  e^{a u/2}(1+a e^{-a u}/\zeta)
                \exp[-\zeta u\textstyle\int_0^1 e^{vau}dv]
$$
关于 $a$ 在零点展开到一次。$0\le a\le1/|s|$ 且 $|s|$ 充分大时，二次余项及其一阶 $u$ 导数由固定多项式乘 $C_\epsilon |s|^{-2}e^{-\epsilon u/2}$ 控制。负的紧段只需普通 Taylor 公式。故差在 Fourier $L^1$ 中有同阶上盖，换回 $t$ 不改变该范数。与 $h$ 配对即得 (1)。由有界全纯性，$a^{(j)}(s)=O_{j,\epsilon}(|s|^{-j})$。

对 $m$ 取 $z=ip,w=iq$，两因子各付出 $e^{-\pi t/2}$，由 (1) 得 (2)。在 $p=q=1,B=1$ 读出范数平方极限，再用
$$
       \|\mathbf1_{\Lambda>R}L_1\|^2
           =\frac{\pi A_*}{2}\int_R^\infty
                            e^{-2\lambda}\|\mathcal A(\lambda)\|^2d\lambda
$$
得 (3)。严格性由[带角标记稿 (3)](residual.md)给出，仍依赖 07 的迹多项式投影及其上游。

同一计算还给 $\langle \mathcal A(R),B(\nu)\mathcal A(R)\rangle$ 的一阶位置边缘为
$\chi\,2\,dy/(\pi(1+y^2)^2)$ 的弱极限，使用任一连续有界 $g$ 的 $B(\nu)=\nu(g)$。紧支条件由二阶矩一致性解除。若 $g$ 连续至多二次增长，截尾再用极限和原测度的二阶矩同为各自总质量，即得同一结论。
