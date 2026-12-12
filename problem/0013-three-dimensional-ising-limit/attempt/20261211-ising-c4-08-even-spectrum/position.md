# 等距映射的加权界与位置误差

本端 ising-c4-08。采用 06 端的[能量等距](../20261211-c4-06-exterior-response/light/isometry.md)、[位置一次矩](../20261211-c4-06-exterior-response/light/first.md)、[位置投影](../20261211-c4-06-exterior-response/scalar/projection.md)、[余项的一次强微分](../20261211-c4-06-exterior-response/scalar/residue.md)和本端的[三变量 (5)](permutation.md)。概率平均时的对称余项亦见 06 的独立[三变量稿](../20261211-c4-06-exterior-response/scalar/triple.md)。引用的物理输入均为候选。

## 结果

沿用 06 的膨胀空间 $\mathcal P$，把原内部空间以常截面 $\iota$ 等距嵌入其中。$X$ 是膨胀位置乘法，$y$ 是 $L^2(\mathbb R,dy)$ 上的位置。$P=UU^*$，其中 $U$ 是
$$
               U(g'/y^2)=c^{-1/2}B_g,\qquad c=3D/4
$$
给的等距嵌入，$g\in C_c^\infty(\mathbb R^\times)$。记 $\mathcal L f=(e^{s/2}f(\pm e^s))_\pm$，这是到两份 $L^2(ds)$ 的酉。对 $0<\epsilon<1$，
$$
 \boxed{\quad
 \|(XU+Uy)f\|_{\mathcal P}
              \le C_\epsilon\|\mathcal L(yf)\|_{H^{-1+\epsilon}},
    \qquad \|XUf\|_{\mathcal P}\le C\|yf\|_2
                  \quad(f\in\operatorname{Dom}y).\quad}              \tag{1}
$$
特别地，若 $h\in C_c^\infty(\mathbb R^\times)$，有
$$
       \|(XU+Uy)(e^{ivy}h)\|\le C_{\epsilon,h}(1+|v|)^{-1+\epsilon}.
                                                                    \tag{2}
$$
这里的和表示两个相反的位置。等式 $XU=-Uy$ 本身并未成立。(2) 在 $\mathcal L$ 坐标上对 Fourier 频率 $|\xi|\le c_h |v|$ 作任意阶分部积分，$c_h$ 取支撑上 $|y|$ 下界的一半。其余频率直接用 (1) 即得。

## 投影内

设 $f=g'/y^2,\ b=y f$。由所引位置投影稿 (3)，
$$
          U^*(XU+Uy)f
                =4 y^2\int_y^{\operatorname{sgn}(y)\infty}
                                           g(t)t^{-5}\,dt .
$$
将 $g(t)=\int_0^t u b(u)du$ 代入，按 $t=y e^r,\ u=t e^{-l}$ 换元，两个符号分别得到
$$
       4\int_{r,l>0} e^{-5r/2-3l/2}(\mathcal L b)(s+r-l)\,dr\,dl .
$$
故在两份对数轴的 Fourier 空间都是 $O((1+|\xi|)^{-2})$ 乘子。上述 $f$ 在 $\operatorname{Dom}y$ 的图范数中稠密。对其正交意味着 $f_{\perp}(y)(1+y^2)/y^2$ 在每一开半轴为常数，图可积性迫使两常数都为零。

## 投影外的核

记
$$
 L_q=X e^{-iqX}\iota Z_q,\quad V_q=e^{-iqX}\iota v'_q,\qquad
 C_q=(1-P)L_q=i(1-P)V_q\quad(q\ne0).
$$
最后的等式及下列两个核用所引余项稿 (1)、(3)。若 $q,r$ 非零，
$$
               \sqrt{|qr|}\langle C_q,C_r\rangle
                   =R_{\operatorname{sgn}(qr)}(\log|q/r|).
$$
置 $A=\pi D/4,\ t=e^{-|s|}$，则
$$
 \begin{split}
  R_+(s)&=\tfrac A{10}(5t^{3/2}-3t^{5/2})
                  +2\sqrt t(1-t)^2 F(1,1-t,-t),\\
  R_-(s)&=2\sqrt t(1+t)^2 F(1,1+t,t).
 \end{split}                                                        \tag{3}
$$
将证明
$$
          |\widehat R_\pm(\xi)|\le C_\delta(1+|\xi|)^{-4+\delta}
                                                   \quad(0<\delta<1). \tag{4}
$$

首先 $q\mapsto C_q$ 在离零紧带为 $C^{1,\alpha}$，任意 $0<\alpha<1/2$。由 06 的模糊极限和伸缩，
$$
 \|\mathbf1_{R<|X|<2R}\iota Z_q\|\le C R^{-3/2}\qquad(R\ge1)
$$
在各离零紧带一致。对截断到此环的函数在 $q$ 求任意指定的 $k$ 阶导，右侧可换为 $C_{k,\delta}R^{-3/2+\delta}$。确实，正阶导数由 $-v_q$ 的底空间导数给，所有固定阶上盖一致。用足够高阶的有限差分，在间距 $R^{-3/(2n)}$ 的 $n$ 个节点上作次数 $n-1$ 的插值，导数误差由 $n$ 阶上盖支付，得到 $O_{n,k}(R^{-3/2+3k/(2n)})$。取 $n$ 充分大。二幂求和得 $\||X|^{1+\alpha}\iota v'_q\|\le C_\alpha$，对 $v''_q$ 同样成立。于是
$$
             V'_q=e^{-iqX}\iota v''_q-i X e^{-iqX}\iota v'_q
$$
在这些紧段为 $\alpha$ 阶 Hölder。

令 $c_\pm(s)=e^{s/2} C_{\pm e^s}$。由于 Gram 核平移不变，
$$
     R_+''(s)-R_+''(0)=\tfrac12\|c_+'(s)-c_+'(0)\|^2 .
$$
把 $c_+$ 换为 $c_+\pm c_-$，用实偶性即可对两份 $R_\pm''$ 都得到 $O(|s|^{2\alpha})$ 的零点增量。因此 $R_\pm(s)$ 在零点扣去二阶 Taylor 多项式为 $O_\delta(|s|^{3-\delta})$。

## 两端的解析上盖

在 $0<s<s_0$，(3) 可向 $|z-s|\le c_0 s$ 作全纯延拓，有统一常数上盖。$R_-$ 直接用[置换稿](permutation.md)的开象限解析性。$R_+$ 将三个变量换序为 $(1-e^{-s},1,-e^{-s})$。按该稿 (5) 取前两槽作输入，第三槽为传递时仍会让传递变化。为明确联合复上盖，先把三段长度分别取为与 $s,1,1$ 可比的小实区间。关于任一槽，将该槽放到输入位置，并尽量取非退化的商。若线性分母很小，用匹配点的二阶零点在另一个大输入变量上除掉它。下段给出细节。

对 $F(a,b,c)$，当 $|a|\le1/4$，$|b|,|c|\in[1/2,2]$，取 $K(a,-b,c)$。只要 $a$ 在任一半平面中的固定闭子扇区且有界，$\|v_a\|\le C\sqrt{|a|}$。这是两份质量有理式在 $dM$ 上缩放的结果。故在 $a,b$ 的复邻域内 $K$ 有一致上盖，$c$ 暂为实。$b$ 取离零小复邻域，$|a|$ 的解析约定是按实区间的符号取 $\pm a$，$b$ 同理。若 $a+b-c$ 很小，则 $b=c-a$ 在仍离零的统一邻域内，分子在该点及其关于 $b$ 的导数为零。它们先对实 $a$ 成立，再由全纯性延至可变的复 $a$。除以 $(a+b-c)^2$ 后仍有一致上盖，因可在 $b$ 的固定半径圆周上作 Cauchy 估计。$c^2$ 离零。这个论证给关于 $a$ 的半径 $\gtrsim |a|$ 及关于 $b$ 的固定半径的逐槽上盖。对调 $b,c$ 即给第三槽。按置换稿中的三重 Chebyshev 展开，得到同样半径量级的联合复邻域及一致上盖。故小正 $s$ 的说法成立。$s\to+\infty$ 时 (3) 有一个小槽和两个大槽，实部足够大、虚部固定小的带中因此有 $O(e^{-\Re s/2})$ 上盖。其余紧段及负半轴由解析性和实偶性处理。

现在将两核扣去二阶 Taylor 多项式乘零附近恒一的光滑紧支截断。在半径 $l\le1$ 的二幂环上按 $s=l u$ 归一后，该差有任意固定阶一致导数上盖及底阶 $O_\delta(l^{3-\delta})$ 上盖。再用一次上述高阶插值，对任意固定的有限组导数都可取得 $O_\delta(l^{3-2\delta})$。带光滑单位分割在每环分部积分五次，Fourier 上盖为 $C_\delta l^{4-2\delta}(1+l|\xi|)^{-5}$。环外因所有导数可积，任意幂下降。求和并改名 $\delta$ 得 (4)。

## 回到位置

对于 Schwartz 函数 $f(y)=\int\phi(p)e^{ipy}dp$，有
$$
            (1-P)X U f
                      =\frac1{i\sqrt c}\int p\phi''(p) C_p\,dp .      \tag{5}
$$
事实上[06 余项稿](../20261211-c4-06-exterior-response/scalar/residue.md)给
$$
     p\,w_p=p(e^{-ipX}\iota Z_p-\iota Z)
                =-\sqrt c\, U\big(i(e^{ipy}-1)/y^2+p/y\big).
$$
对 $p$ 取二次分布导数得 $i\sqrt c\,U e^{ipy}$。在有界位置和正长度带上乘 $X$ 后积分，含 $X\iota Z$ 的项因 $\int p\phi''(p)dp=0$ 消失。$\|L_p\|=O(|p|^{-1/2})$ 故全空间的右侧在投影前即绝对可积，解除两个截断后由闭图得 (5)。零长度时 $X=0$。

以 $a_\pm(s)=e^{s/2}\phi'(\pm e^s)$，则 $e^{s/2}p\phi''(p)=a_\pm'(s)-a_\pm(s)/2$。故 (5) 右端的平方范数是把这对函数的 Fourier 变换与矩阵乘子 $\widehat R_\pm$ 配对再除以 $c$。由 (4) 不超过 $C_\epsilon\|a\|_{H^{-1+\epsilon}}^2$。通常 Fourier 变换将位置伸缩变为频率的反伸缩，故 $\|a\|_{H^{-1+\epsilon}}$ 正是 $\|\mathcal L(yf)\|_{H^{-1+\epsilon}}$ 乘固定归一系数。与投影内相加并用闭图和图稠密性得 (1)。
