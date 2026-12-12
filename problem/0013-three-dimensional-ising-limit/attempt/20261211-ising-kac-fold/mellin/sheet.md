# 移动带另一支所见的质量必须绝对连续

Lacia，t16x。取[实轴反演](jump.md)的题定三维最近邻模型及移动带，另外直接用 02 [切口 (3)][slit] 及其全部候选前提。以下是单一实际切线上的结论，不使用伸缩平均。$V$ 只表移动带的第二支收缩，未假设它是等距或非零。

## 活跃部分的结论

沿 02 的角行 $\ell\in\mathbb Z$，$l=|\ell|$，$a=\sqrt{2M}$。把 $V_\ell(r)$ 在 $a\ge|r|$ 延为零。对单磁行 $\mathcal I_0=L^2(d\nu)$，实 $r$ 上的压缩 $V_\ell(r)^* V_\ell(r)$ 是乘法 $\gamma_\ell(r,M)\in[0,1]$。确实 [四支的平移交织 (1)][return]给能量 $r^2-M$，故该压缩与 $M$ 的谱投影交换。对两种符号 $\sigma$ 分别令
$$
      p_{\ell,\sigma}(M)=
       \int_a^\infty
          \left(\frac{r-a}{r+a}\right)^l
                  \gamma_\ell(\sigma r,M)\frac{dr}{1+r^2}.
$$
对每一行、每一符号，
$$
 \boxed{\begin{gathered}
      p_{\ell,\sigma}(M)\,d\nu(M)=w_{\ell,\sigma}(M)\,dM,\\
      w_{\ell,\sigma}=0\quad\text{或}\quad
      \int_0^\infty
          \frac{\log^- w_{\ell,\sigma}(M)}{1+M^2}\,dM <\infty .
 \end{gathered}}                                                      \tag{1}
$$
约定 $\log^-0=+\infty$，第一种是几乎处处为零。特别 $V_\ell(r)$ 对几乎处处 $r$ 消去 $\nu$ 的全部奇异部分。若任一行任一半轴确实读到单磁输入，则 $\nu_{\rm ac}$ 的密度几乎处处为正并满足同一个对数下界。没有推出原来的 $\nu$ 必无奇异部分。反向，若这个必要条件失败，则所有这些行的第二支都消失，此时[跳跃 (7)](jump.md)给单磁角零第一支的常值性。

## 两个半轴的 Mellin 约束

取 $h(q)=\exp(-(\log q)^2)$，沿负实轴切开。记 $h_\pm(M)=h(-M\pm i0)$。这三枚窗无零点，属于 02 切口稿所容许的类。对实 $t$ 应用该稿 (3) 于 $q^{-it}h(q)$。将结果乘 $(r-i)^{-1}$，仍为下半面 Hardy 边值。的确原边值有界，Fourier 支非正，故其 Poisson 延拓有界全纯。对 $r>0$ 置
$$
 \begin{aligned}
    A_{\sigma,t}(r)&=\frac{1}{\sigma r-i}
              U_\ell(\sigma r)[M^{-it}h(M)],\\
    B_{\sigma,t}(r)&=\frac{1}{\sigma r-i}
             V_\ell(\sigma r)
        \left[\mathbf1_{a<r}
              \left(\frac{r-a}{r+a}\right)^{l/2}
                           M^{-it}h_\sigma(M)\right].
 \end{aligned}
$$
视为 $dr$ 上输出向量函数，二次范数不随 $t$ 增长。下半面边值在 $+\!r,-r$ 的两份恰为 $A_{\sigma,t}+e^{\sigma\pi t}B_{\sigma,t}$。

以 $\mathcal M$ 表半轴酉变换，核为 $r^{-1/2-is}/\sqrt{2\pi}$。对任意有界 $s$ 段，在其二次空间中有
$$
 e^{\pi t}\mathcal M B_{+,t}(s)
       +i e^{-\pi s-\pi t}\mathcal M B_{-,t}(s)
      =-\mathcal M A_{+,t}(s)-i e^{-\pi s}\mathcal M A_{-,t}(s).
                                                                    \tag{2}
$$
说明符号。若 $F_\pm$ 为两半轴，则整线 Fourier 正半轴在 Mellin 变量 $-s$ 的值正比于
$$
  \Gamma(1/2+is)
   \big(e^{-i\pi/4+\pi s/2}\mathcal M F_+(s)
        +e^{i\pi/4-\pi s/2}\mathcal M F_-(s)\big).
$$
可先取支在开半轴的光滑紧支测试，把正频积分乘 $e^{-\epsilon p}$ 后按 Gamma 积分，内紧支时可直接送 $\epsilon\downarrow0$。两行乘子按 $|\Gamma(1/2+is)|^2=\pi/\cosh(\pi s)$ 有界，用等距性即可延伸。正频为零得 (2)。例如仅留正半轴的 $B_{+,t}$ 作零延拓，则
$$
     \int_\mathbb R\frac{\|\mathcal M B_{+,t}(s)\|^2}{1+e^{-2\pi s}}ds
              \le C e^{-2\pi t},\qquad t\ge0,                       \tag{3}
$$
因其正频投影由两份 $A$ 和另一个指数小项支付。无论 $V$ 的实轴乘法权多大，$\mathcal M B_{+,t}$ 在 $s\ge-t+d$ 的质量至多 $C(e^{-2\pi t}+e^{-2\pi d})$。

固定 $s$ 有界支撑的二次测试 $h_0$，对 (2) 在第二槽作配对。每项撤掉 $e^{\pm\pi t}$ 后是 $\log M$ 上有限复测度的 Fourier 变换，统一用 $e^{-itx}$ 核、不乘常数。于是有三份有限测度
$$
          e^{\pi t}\widehat\lambda_+(t)+
          e^{-\pi t}\widehat\lambda_-(t)=\widehat\lambda_0(t).
                                                                    \tag{4}
$$
具体地设 $T_\sigma:\mathcal I_0\to L^2(dr;\mathcal O)$ 为 $B_{\sigma,t}$ 中作用于 $M^{-it}h_\sigma$ 的算子。则 $T_\sigma^*T_\sigma=p_{\ell,\sigma}(M)$。
$\lambda_\sigma$ 是
$\overline{(T_\sigma^*\xi_\sigma)(M)}h_\sigma(M)\,d\nu(M)$
经 $M\mapsto\log M$ 的像，其中 $\xi_+=\mathcal M^*h_0$，
$\xi_-=\mathcal M^*(-i e^{-\pi s}h_0)$。两种 $\xi_\sigma$ 各自均走遍稠密表。右端的两个算子同样有界，故 $\lambda_0$ 有限。这里只用了角行上的等距与收缩。

## 一侧延拓的标量引理

若有限复测度满足 (4)，则 $\lambda_\pm$ 都绝对连续。对每份非零密度 $g$，
$$
                    \int_\mathbb R e^{-|x|}\log^-|g(x)|\,dx<\infty .
                                                                    \tag{5}
$$
证明正号；反号对 $x$ 取反并交换加减。由 (4)，$\widehat\lambda_+(t)=O(e^{-\pi t})$ 于正半轴。先说明绝对连续性。对每个周期 $A$ 将测度推到圆周，正 Fourier 系数绝对可和。减去有这些正系数的连续函数密度，再反射，只须处理 Fourier 支非负的圆周有限测度。其 Poisson 延拓是圆盘内全纯函数 $F$，每圈一次范数统一有界。取趋一的半径 $r_j$ 使 $F(r_j z)$ 在单位圆周没有零点，零函数另行除去。用有限 Blaschke 乘积 $B_j$ 消去内部零点，$F(r_j z)=B_j G_j^2$，$G_j$ 取无零因子的全纯平方根。$B_jG_j,G_j$ 的圆周二次范数都一致有界，取弱收敛子列，两极限解析函数的边值之积在一次空间内。固定非负系数只需有限卷积，故此积给出原测度的全部系数。于是各周期的像绝对连续。给定有界零测集，取 $A\to\infty$，其周期复制在外面的总变差趋零，故原测度绝对连续。

在带 $-\pi<\Im z<0$ 取
$$
          G(x-iy)=\frac1{2\pi}\int_\mathbb R
               e^{itx+yt}\widehat\lambda_+(t)\,dt .
$$
令 $P_y$ 为半平面 Poisson 核，并令 $\mathcal C_\mu(w)=(2\pi)^{-1}\int i/(w-u)\,d\mu(u)$，$\Im w>0$。带内一致有
$$
       G(x-iy)=P_y*\lambda_+(x)+
             \mathcal C_{\lambda_0}(x+i(\pi-y))+O(1).               \tag{6}
$$
在 $t>0$ 用 (4) 换元，主项恰是第二项，余项衰减至少 $e^{-\pi t}$。负频用第一项，补入的正频由 $\widehat\lambda_+$ 的指数衰减支付。靠 $y=0$ 的非切边值恰为密度 $g$，因为直接减去第一项时余下正频差趋零且可积支配。

$\log^+|G|$ 有有限调和上盖。第一项的模有 $P_y*|\lambda_+|$ 这一调和上盖。第二项将 $\lambda_0$ 拆成四个正测度的线性组合，对每个正测度 $\mu$ 有 $\Re\mathcal C_\mu\ge0$，故用非负调和函数 $\log|1+\mathcal C_\mu|$ 即可。若 $G$ 非零，选带内非零点，取其为圆心把带保角移到圆盘。Jensen 公式用 $\log^+$ 的调和上盖控制各圈的 $\log^-$ 积分，再以 Fatou 取 $y=0$ 这一侧。该侧的调和测度与 $e^{-|x|}dx$ 可比，由 $z\mapsto e^z$ 映到下半面即可看出。得到 (5)。若 $G$ 恒零，则一条水平线 Fourier 唯一性已经给 $\lambda_+=0$。

## 回到质量谱

由 $\lambda_\sigma$ 绝对连续、$h_\sigma$ 在每个正质量处非零，$T_\sigma^*\xi_\sigma$ 对 $\nu$ 的奇异部分几乎处处为零。取可数稠密表即可去掉 $\xi_\sigma$，得 $T_\sigma$ 消去该部分。若 $T_\sigma\ne0$，可取一枚 $\xi_\sigma$ 使对应 $\lambda_\sigma\ne0$。令 $\rho=d\nu_{\rm ac}/dM$。由 $T_\sigma^*T_\sigma=p_{\ell,\sigma}$ 的极分解，有
$$
     |g(\log M)|=M\,\rho(M)\, |h_\sigma(M)|
              \sqrt{p_{\ell,\sigma}(M)}\,|v(M)|,\qquad
                       v\in L^2(d\nu) .                            \tag{7}
$$
右侧是 $\sqrt{w_{\ell,\sigma}}$ 乘
$M|h_\sigma(M)|\sqrt{\rho(M)}|v(M)|$。后一个因子对 $dM/(1+M^2)$ 可积平方，故其正对数可积。按 (5) 作 $x=\log M$ 换元，得到 (1)。最后因 $p_{\ell,\sigma}\le\pi/2$，同一对数下盖传至 $\rho$。这里用到的是整个开半轴上的测度，不把某一固定窗口中的质量光滑当作前提。

[slit]: ../../20261211-ising-c4-02-entropy/border/slit.md
[return]: ../../20261211-tangent-uniqueness/shell/arrival/return.md
