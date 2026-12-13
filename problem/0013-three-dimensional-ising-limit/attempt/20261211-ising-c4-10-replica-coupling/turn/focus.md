# 固定一个角阶，只择极化方向

ising-max-10，Lacia。接[相切方片 (3)–(7)](cap.md)（3f8fd452）及所列候选前提。另用 t16v [相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)（Git blob d499381e）。本页把从真空腿取方片读数所需的精度单列出来。达到精度的输入和具体指数另列。

## 只在一份局部单位要求的误差

固定题定一条实际磁切线 $X$，$j=N^2$ 为大正整数。方片稿的 $n$ 就取 $j$。沿用
$$
   \ell=1/N,\ t=1-4/N^2,\quad U=X_\ell,\quad r=N^{-\theta},\
   B=\sqrt{Nr},\ d=r/B,\ D=\sqrt r/h_U(1/d),\qquad 0<\theta<1 .
$$
$\xi$ 为正反推进平均的磁真空腿，$F=P_1\xi$，$\mathcal L$ 为完整真面磁首项，$\lambda_F$ 为方片读数的首项。若沿所取列
$$
   \boxed{\quad
      \sqrt N h_U(1/d)
         \left(\|\xi-F\|_2+
                     \|\mathcal L\xi-\lambda_F\|_{\dot H^{-1/2}}\right)
                                                    \longrightarrow0 ,
         \quad}                                                     \tag{1}
$$
则沿该列，**没有例外阶**，
$$
       \boxed{\qquad
             c_j\ge c\,\frac{N}{h_X(N/d)}
                       =c\,\frac{\sqrt j}{h_X(j^{(3+\theta)/4})}.
             \qquad}                                               \tag{2}
$$
本页常数不要求事先指定 $X$。核心是先用一只频宽一的二维窗压下平面范数，再以一根随窗选择的轴在三维中压下欧氏角投影范数。

## 同时压下两项误差

取实非负光滑概率窗 $\chi$ 支在半径 $1/10$ 的平面圆内。$v=v_\omega=(\cos\omega,\sin\omega)$，$|\omega|\le c_0/(Nr)$。定义
$$
           S_v F=\int_{\mathbb R^2}
                      \chi(a)e^{-iNv\cdot a}\,\tau_a F\,d^2a ,
$$
$\tau_a$ 将方片读数移往正方向。该读数仍在 $U$ 的固定小片内，半边长至多 $1.1$，换回原长后严格在单位球内。给 $S_v\xi$ 同样操作，不要求 $\xi$ 本地可读。

记 $\operatorname{Av}$ 是上述角区间的归一平均。任意平面 Hilbert 向量 $u$，
$$
              \operatorname{Av}\|S_v u\|^2\le C r\,\|u\|^2.         \tag{3}
$$
确实对任意动量 $p$，$\int |\widehat\chi(p-Nv)|^2d\omega\le C/N$，因为在半径 $N$ 的圆上取快降函数积分，中心对准哪处都成立。按真面平移谱即可。

取 $E=\lambda_F-\mathcal L\xi$。在方片稿 (7) 的证明中只保留 $j=N^2$ 一项，且对 $H_v(y)=(t+i v\cdot y/N)^j$ 使用
$$
            \widetilde H_v(y)=\int\chi(a)e^{-iNv\cdot a}H_v(y+a)d^2a .
$$
乘固定截断后仍是 $e^{iN v\cdot y}$ 乘共同光滑幅，故
$$
              \operatorname{Av}|E(\widetilde H_v)|^2
                            \le C N r\,\|E\|_{\dot H^{-1/2}}^2 .    \tag{4}
$$
实为 Fourier 核在角上平均后至多 $C r$，改为权 $1/|p|$ 在 $|p|\asymp N$ 付 $N$，其余段按快降。由 (1)，(3) 对 $u=\xi-F$ 给 $o(r/N)$，(4) 右侧是 $o(D^2)$。

## 真波在窄窗中的代价

有
$$
                 \sup_\omega\|S_v\xi\|^2\le C r/N .                 \tag{5}
$$
用方片稿的磁谱表达。在 $|p|\asymp N$ 条带上，两项余弦各自所得的磁振幅均有
$$
           C_m D (1+M d)^{-m}
$$
的上盖，$M$ 为物理质量。确实用纵向模板 Fourier 快降，纵向频率乘窗口宽度的绝对值为
$$
        d\, |p_1\cosh(\log B)\pm\sqrt{|p|^2+M^2}\sinh(\log B)|.
$$
若 $M d$ 充分大，则其下盖为
$c r(\sqrt{|p|^2+M^2}-|p|)-C d |p|/B$。
末项可比常数或更小，首项在 $M\le N$ 时至少 $c(Md)^2$，在 $M\ge N$ 时至少 $c r M$。故任意固定幂均可用。谱积分测度 $d^2p\,d\rho_U(M)/\sqrt{|p|^2+M^2}$，角窗在 $p$ 方向平方积分有共同上盖，质量积分至多 $C h_U(1/d)^2$，得 (5)。离带时直接用 $\|\xi\|\le C$ 和窗口快降。这里的角窗指 $S_v$ 所用二维平移窗的 Fourier 变换，未把单磁连续谱作单一质量近似。

另一方面
$$
                   |(\mathcal L\xi)(\widetilde H_v)|\ge c D .       \tag{6}
$$
在方片稿 (4) 中用平移后的测试。对短相位一项，原角上 $|v\cdot z-\tau|\le C c_1/N$，$c_1$ 是可选小的磁窗模板支撑常数。乘 $e^{-iNv\cdot a}$ 后相位只余 $O(c_1+N^{-1})$，模在固定正紧段。长相位仍按原稿在磁窗的纵坐标分部一次，额外平移不改变分母且幅度有同一上盖。故 (6) 成立。

由 (3)–(6) 选**同一** $\omega$，记 $G=S_v F$，便有
$$
            \|G\|_2\le C\sqrt{r/N},\qquad
                  |\lambda_G(H_v)|\ge c' D .
$$
第二式用平面首项的平移协变和二次连续性，$\lambda_G(H_v)=\lambda_F(\widetilde H_v)$。如同方片稿末节，原球的面积归一最高权实心谐多项式对应的读数满足
$$
           |\ell_{Y_{j,\omega}}(G)|\ge c''\sqrt r/h_X(N/d).         \tag{7}
$$

## 三维角投影

令 $P^{\rm ang}$ 为在 $(e_0,v)$ 平面旋转下，与 (7) 匹配的一个带号 $j$ 次 Fourier 投影。极化张量为 $((e_0+i v)/\sqrt2)^{\otimes j}$。故投影前后 (7) 相同。这个 $G$ 整体翻号奇且在单位球内半径 $C/N$ 的小片上，片心 $t e_0$。有
$$
                     \|P^{\rm ang}G\|_2^2\le C\|G\|_2^2/N .        \tag{8}
$$
具体绕该轴转角 $s\in[-\pi,\pi]$ 后，两片心距为 $2t|\sin(s/2)|$。两读数的内积绝对值至多 $C(1+N|s|)^{-2\alpha}\|G\|_2^2$。小距离用 Cauchy；大片距分别将两读数向各自半径为该距离小固定倍的面作条件替换。各上盖为 $C(N|s|)^{-\alpha}\|G\|_2$，由中心化和内外相对混合。可在格上先对两个分离小盒传出，再用开盒内有界连续柱函数逼近传到实际切线，不需格上任意角反射。面磁窗资料由任意薄邻域可读。因 $2\alpha>1$ 积分得 (8)。

最后 $\|P^{\rm ang}G\|_2\le C\sqrt r/N$，而 (7) 保留。用 $c_j$ 的定义得 (2)。这里 $P^{\rm ang}$ 只投一根轴的模式，可能同时保留更高自旋，并不影响用整个球内二次空间的范数上盖。
