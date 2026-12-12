# 卷积的下一条 Mellin 线

引用[卷积式](convolution.md)、[联合谱式](joint.md)和[位置尾](slit.md)。写 $D$ 为每个无迹标签的范数平方，$b=\|F_2+G_2\|^2/2$，$s=3/2-i\xi$。需要额外的接触归一 $\|\sqrt\kappa Z_1\|^2=\pi D/4$，所以 $a=12D$。

## 一条不需联合谱的同余式

存在全纯函数 $L_+(\xi),L_-(\xi)$，定义在 $|\Im\xi|<3/2$，连续到两边界，满足
$$
 \begin{aligned}
       f+g &=4p+L_+,\qquad &&L_+(3i/2)=4D,\\
       f-g &=-4q+L_-,\qquad &&L_-(3i/2)=4b-4D .
 \end{aligned}                                                       \tag{1}
$$
左边等式先指 $|\Im\xi|<1/2$。因此若额外知道某个左端的延拓，右端对应的 $p$ 或 $q$ 便也有延拓。

确实由卷积式，
$$
       L_\pm=\mathcal K f\ \mp\ 2\mathcal K(p+q)\ \pm\ D .
$$
这里 $\mathcal K$ 为卷积 $k(x)=2x/\sinh(\pi x)$。对 $h=f,p+q$，当 $1<\Im z<3/2$ 时
$$
      (\mathcal K h)(z)=\int_{\mathbb R} k(z-t)h(t)dt+4 h(z-i).
$$
右端是从下方的全纯延拓。将 $t$ 轮廓上移到高度小于 $1/2$、大于 $\Im z-1$ 的水平线再移回，极点在 $t=z-i$，留数为 $2i/\pi$，故出现 $+4$。竖边消失由[卷积稿 (3)](convolution.md)的带内分子迅速衰减和两个 Gamma 因子的模给出。也可按极点附近的小圆弧局部延拓。于是对这两个实偶的 $h$，
$$
       (\mathcal K h)(3i/2)
           =4h(i/2)-3\int h(t)\operatorname{sech}(\pi t)\,dt .
$$
应用[卷积稿 (2)](convolution.md)即得 (1)。下边由共轭对称性。

## 三阶矩有限时的边界检验

令 $\rho=(d,\nu(dy)d)$，$d=u_t(1)$。使用[位置尾 (3)](slit.md)的推导，不要求联合谱。若
$$
                     \int |y|^3\log(2+|y|)\,d\rho(y)<\infty,         \tag{2}
$$
则 $p$ 沿 $s\uparrow3$ 的延拓值必须满足
$$
                               p(3i/2)=-D .                          \tag{3}
$$
若只知三阶矩有限，但 $E_0u_t(s)$ 所见 $\eta$ 只有有限个值，且有[位置尾末节](slit.md)的联合谱及强对易条件，仍得 (3)。

证明时按[径向表示 (5)](../radial.md)，
$$
          f(\xi)+g(\xi)=
                  \frac{4\cos(\pi s/2)}{1-s}(d,\nu(|y|^s)u_t(s)).
                                                                    \tag{4}
$$
先在 $1<\Re s<2$ 成立。对 $2<\Re s\le3$ 的紧片，按[位置尾](slit.md)右边界的二幂求和，若要求 $\Re s$ 与 $2$ 保持固定正距离，有
$$
   \|\nu(\{|y|>R\})^{1/2}u_t(s)\|
           \le C R^{-3/2}(1+\log R)^{\Re s-2}\quad (R\ge2).
$$
在经过 $\Re s=2$ 的小紧片，零端也可用较弱的 $\|B_R\|\le1/R$ 配合原来的 $L^{-1}$ 上盖，得到局部一致 $O(R^{-1})$，足以用三阶矩有限将 (4) 延到 $\Re s<5/2$。对 $2<\Re s<3$ 用前一上盖和 Cauchy 可在紧片上逐环带作全纯求和，故同一公式延至 $3$ 以前。令
$$
                m_j=\int_{2^j<|y|\le2^{j+1}} |y|^3d\rho .
$$
对实 $s$ 靠近 $3$，$j$ 带在 (4) 内积的贡献至多
$C 2^{-(3-s)j}(1+j)\sqrt{m_j}$。条件 (2) 给 $\sum_j(1+j)m_j<\infty$。取尾部 Cauchy 再让分界点趋大，
$$
          \lim_{s\uparrow3}(3-s)\sum_{j\ge1}
                         2^{-(3-s)j}(1+j)\sqrt{m_j}=0 .
$$
有限低谱的情形因 $E_0d=d$，只需 $E_0u_t(s)$ 的尾。按[位置尾末节](slit.md)有限维张成可在 $s$ 的紧片去掉 $1+j$，于是 $\sum m_j<\infty$ 已足够。两种情形都由余弦零点给 $f+g\to0$，再用 (1) 得 (3)。

## 联合谱下的一阶读数

对[联合谱稿](joint.md)的 $t$ 标签设
$$
     B_{\eta,c}(r)=
             \frac{\cosh(\pi r)}{\cosh(\pi(r-c))+\cos(\pi\eta)},
       \qquad \mathcal J(r)=\int c B_{\eta,c}(r)d\sigma_2 .
$$
实轴几乎处处有
$$
                  p(r+i)-p(r-i)=2i\{rD-\mathcal J(r)\}.             \tag{5}
$$
这里 $p$ 在开带 $|\Im\xi|<1$ 的延拓直接由[联合谱 (6)](joint.md)给出。确实最接近的可能极点 $\xi=c\pm i\eta$ 已由分子消去，剩余极点在 $|\Im\xi|\ge 2-\eta>1$。用闭子带上的一致收敛和连续边值的几乎处处版本。对实 $r$，$K_{\eta,c}(r+i)-K_{\eta,c}(r-i)=4i(r-c)B_{\eta,c}(r)$，积分并用[联合谱 (4)](joint.md)即得。取边值时，$\eta$ 远离一的部分可直接支配，靠近一和 $c$ 靠近 $r$ 的部分，核在 $0<\delta<1/4$ 时由 $C_r/(|r-c|+1-\eta+\delta)$ 上盖，取 $\xi=r\pm i(1-\delta)$。按实 $r$ 的有界区间积分，该上盖至多付 $C(1+|\log(1-\eta)|)$，由 $\tau_2$ 有限可积。故所用几乎处处边值存在。

如果 (4) 已全纯延到 $\Re s<3$，则由 (1) 可沿实 $r$ 将 (5) 右端的 $\mathcal J$ 作全纯延拓到正虚高度 $1/2$ 以前。若还有 (3)，必须
$$
                   \lim_{\delta\uparrow1/2} \mathcal J(i\delta)
                                      =-i b/8 .
$$
这里按 (5) 的延拓读取，不能将 $\mathcal J(i\delta)$ 直接写成对 $c B_{\eta,c}(i\delta)$ 的积分。后者在 $\eta>1/2$ 时会遇到联合谱中的极点。尚未从联合谱正性排除该负虚数极限，也没有由三阶矩有限自动推出 (2)。
