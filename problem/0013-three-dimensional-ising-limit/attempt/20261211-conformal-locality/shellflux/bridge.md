# 线段缺陷等于光面波的端点外配对

使用[共纵坐标 (2)](pair.md)、[位移剖面 (1)–(5)](profile.md)及其上游。另用 06 的[线段稿 (6)](../../20261211-c4-06-exterior-response/filter/segment.md)、07 的[逐切线谱支撑 (1)、(6)–(7)](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)和 02 的[调和波 (1) 的近似](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似)。后者用于单枚切线的细节如下。以下均为条件推导，不假设尺度律。

## 结论

给定分离有界区间 $I<J$，$\eta\in C_c^\infty(I\times J)$ 实。写 $f$ 为与两区间隔正距的一枚实光滑紧支横窗；$\chi$ 为另一实光滑紧支窗，在 $f$ 的支撑上恒为一。仍用 $G_f$ 作完整光面位置 $Y+\tau$ 的剖面乘子。令 $J_\ell$ 为实时间 $-M^{-2}\Theta_M$ 的质量波标号，规范为 $J_\ell^*J_\ell=1$ 于 $L^2(d\rho_0)$，实时间迹的 Wick 符号按 [08 的实时间约定](../../20261211-ising-c4-08-even-spectrum/operator.md) 取负，故配回正的欧氏 $M^{-2}\Theta$。

在 $2\beta-1<s<1/2$ 有下式。$J_\ell1$ 在左边要乘完括号后再按图极限解释。
$$
 \begin{gathered}
     R_f=\chi(Y)\big(f(Y)-G_f\big)J_\ell1\in\mathcal H_*^s,\\
 \boxed{\quad
  \left\langle \Lambda_a(r,\ell),\
          \int_\mathbb R f(y+\ell)\eta(y,y+r)\,dy \right\rangle
                   =-\langle R_f,\zeta_\eta\rangle .
       \quad}                                                       \tag{1}
 \end{gathered}
$$
右边按 $\mathcal H_*^s,\mathcal H_*^{-s}$ 对偶，值不依赖 $\chi$。可在 $\mathcal H_*^s$ 取 $R_f$ 的显式形式
$$
              R_f=-2\chi(Y)\big(f(Y)-G_f\big)Z,\qquad
              Z=J_t1\quad\text{于 }\Lambda=\sqrt{\kappa}>0 .         \tag{2}
$$
$\kappa$ 是内部概率的二阶矩，$\Lambda$ 没有下标时表示长度。$Z$ 的正长度解释来自 07 谱支撑稿 (6)。$R_f$ 是内部长度正谱上的向量，不能删去括号中的任一项单独求图范数。由 (1) 还知左边在固定 $f$ 上关于 $\eta$ 为 $L^2(I\times J)$ 连续泛函。

## 正长度正则化

取 $H$ 为光滑紧支偶函数的 Fourier 变换，实值，$H(0)=1$。记
$$
      S_e=J_\ell[H(eM)],\qquad e>0 .
$$
由逐切线谱支撑，有
$$
 \begin{aligned}
    &\|S_e\|\le C e^{-1/2},\qquad
       \|M^2 S_e\|\le C e^{-5/2},\qquad
       \mathbf1_{\{\Lambda>C e\}}M^2 S_e=0,\\
    &\mathbf1_{\{\Lambda>C e\}}S_e
          =-2\mathbf1_{\{\Lambda>C e\}}Z,\qquad
        \|\mathbf1_{\{\Lambda>d\}}Z\|\le C d^{-1/2}.
 \end{aligned}                                                      \tag{3}
$$
前两式由 $\rho_0([0,R])\le CR$。第三式因 $M^2H(eM)$ 的余弦原像支在 $[0,Ce]$ 且积分为零，故三半阶原像也支在那里。第四式对 $J_c=J_t+J_\ell/2$ 直接用余弦支撑。对整个 $H$ 类只需原像在一固定紧集有一致光滑界，常数可共同选。若以 $h$ 作物理截锥的长度平方，则 $\kappa\le h$ 且强对易已够此处使用。

对内部乘子
$$
             D_Y=f(Y)I-\int f(Y+\tau)\,\mu(d\tau)
$$
有 $|D_Y|\le C_f\min(1,\Lambda^2)$，因为一阶矩为零，同样适用于任意固定阶 $Y$ 导数。按 (3)，
$$
         D_Y S_e\ \longrightarrow\ -2D_Y Z
                                  \qquad\text{于内部二次空间}      \tag{4}
$$
误差至多 $C_f e^{3/2}$ 于 $0<e\le1$，导数同理。还需图正则性。对 $M$ 型用 02 的[有界内部乘子 (1)](../../20261211-ising-c4-02-entropy/review/internal.md)，有
$$
  \|M D_Y S_e\|^2=
     \langle S_e,\Gamma_{D_Y}S_e\rangle
            +\Re\langle M^2S_e,D_Y^2S_e\rangle,\qquad
        0\le\Gamma_{D_Y}\le C_f\min(1,\Lambda^2).
$$
第一项在 $\Lambda\le C e$ 用 $\|S_e\|^2\le C/e$，余下用 (3) 的二幂尾；后一项因 $M^2 S_e$ 的长度支撑至多 $C e$，绝对值上盖为 $C e^{-3}\min(1,e^4)$。故两项之和在所有 $e>0$ 一致有界。乘上 $\chi(Y)$，由 $k=-i\partial_Y$ 及 (4) 的导数上盖，得到 $\mathcal H_*^1$ 的一致上盖。按插值在所有 $\mathcal H_*^s$，$0\le s<1$，均有 (4) 乘截断后的强收敛。这定义了 (2)。

## 欧氏径向导数

在欧氏时间轴取高度 $\rho>0$，纵坐标为零，横坐标为 $x$ 的 $Q=M^{-2}\Theta$ 真空波。以 $f(x)$ 积分，与横点 $y,z$ 和共同纵坐标零的真面磁乘积作配对，横点测试为 $\eta(y,z)$。记结果为 $q(\rho)$。按[两横窗稿](pair.md)取正纵宽再令宽度趋零，质量波和磁波在正时间上各自有平方范数，半群可各分一半。用 $K_*^2=M^2+k^2$ 和 $dp/(4\pi E)$ 得
$$
    \rho q'(\rho)
       =-\frac1{2\pi}
           \left\langle m(\rho K_*) f(Y)J_\ell1,\,
                                     \zeta_\eta\right\rangle ,
 \qquad
    m(u)=\int_0^\infty e^{-\sqrt{v^2+u^2}}\,dv .                    \tag{5}
$$
即先对 $\rho$ 微分去掉 $E$ 分母，再对 $p$ 取两边的积分并令 $v=\rho|p|$。积分在固定正 $\rho$ 可绝对交换，由正时间指数和 (2) 型负阶界即可。

可把 (5) 中的 $m(\rho K_*)$ 换成 $m(\rho M)$，误差为 $O_{f,\eta}(\rho^{1/2-s})$。确实 $|m'(u)|\le C e^{-cu}$ 于 $u>0$，而 $K_*-M\le|k|$。故作用在 $f(Y)J_\ell1$ 上的误差，在 $\mathcal H_*^s$ 中的范数平方至多
$$
 C\int |\widehat f(k)|^2 \rho^2 k^2
          \int (1+k^2+M^2)^s e^{-c\rho M}\,d\rho_0(M)\,dk
                                   \le C_f\rho^{1-2s}.
$$
此处 $s<1/2$ 必须严格。对调换后的式子，[剖面稿 (4)](profile.md#缺口内的模位移)给 $G_f\zeta_\eta=0$，因此可扣去 $\chi(Y)G_fJ_\ell[m(\rho M)]$。理由是 $\chi(Y)$ 与 $G_f$ 对易，$\chi(Y)J_\ell[m(\rho M)]$ 在固定 $\rho$ 属于 $\mathcal H_*^1$，$G_f$ 可移到另一端。

## 去掉径向截断

有
$$
                   m(u)=\int_0^\infty
                           \cos(tu)(1+t^2)^{-3/2}\,dt .             \tag{6}
$$
例如用 $e^{-\sqrt{v^2+u^2}}$ 的一维 Gaussian 混合
$$
 \frac1{\sqrt\pi}\int_0^\infty
        w^{-1/2} e^{-w-(v^2+u^2)/(4w)}\,dw
$$
先积 $v>0$ 再对 $u$ 作余弦变换即可。混合公式可先对 $r=\sqrt{v^2+u^2}>0$ 求导并作 $w\mapsto r^2/(4w)$ 换元，得到负自身，零点取值一。

在 (6) 右侧用非负偶光滑分割取 $t\lesssim1$ 及 $t\asymp 2^j$，$j\ge1$。各带归一到质量一后将 $t$ 除以 $2^j$，所得是前文允许的 $H_j$ 的余弦原像，支撑及光滑界可共同选。原各带质量和为一且第 $j$ 带为 $O(2^{-2j})$。在 (5) 的已扣项中遂可用 $S_e$，其中 $e=\rho 2^j$。固定 $\rho$ 的换序直接由 (3) 及 $\|M S_e\|\le C e^{-3/2}$。由 (4) 后的一致图上盖可按质量求和并令 $\rho\downarrow0$，得到
$$
                   \lim_{\rho\downarrow0}2\pi\rho q'(\rho)
                                      =-\langle R_f,\zeta_\eta\rangle .
$$
另一方面，06 的[线段展开 (6)](../../20261211-c4-06-exterior-response/filter/segment.md)正把左侧识别成 (1) 的左边，在线段外部由半空间的共同分离及反射得零。这证明 (1)。

## 界限

公式 (2) 的 $\Lambda>0$ 部分可由 02 的调和能量控制，但并未证明它同 $\zeta_\eta$ 的配对为零。[剖面稿](profile.md)控制的是负阶波与光滑剖面的作用；将 $D_Y$ 中的 $G_f$ 直接消去后剩下的 $f(Y)J_\ell1$ 不在所需的正阶空间，不能借此消去整个配对。
