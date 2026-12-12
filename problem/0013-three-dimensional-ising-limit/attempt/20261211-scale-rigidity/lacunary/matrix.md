# 不同半径在同一次推进中的相位亏损

采用[混合径向谱 (1)–(6)](phase.md)、[谱锥增益 (1)](cone.md)、[绝对亏损 (1)–(3)](defect.md)、主端[弱方程段](../sphere/residue.md#弱方程不需整份物理能量)及各自候选输入。这里固定一条实际切线 $X$。对各个半径单独归一，允许没有共同的磁单位因子。无须弱极限的磁零点公式，亦无须磁幅度非零。

## 同一坐标中的列

采用[绝对亏损](defect.md)的 $\epsilon,r,l,s,\theta$，故 $r^2-l^2=2$，$s r^2=1+\epsilon^2$。给定有限个正数 $\alpha_i$，令
$$
 \begin{aligned}
   Y&=X_{[r]},\qquad
   \lambda_i=\lambda^Y_{\alpha_i}\to d_i,\qquad
   \delta_i=(\lambda_i-1)/2,\qquad \delta_i^*=(d_i-1)/2,\\
   Z_i^\epsilon&=c_i U_\epsilon e^{\alpha_i l P_X}v^X_{\alpha_i r}
           =c_i U_\epsilon e^{\theta\alpha_i P_Y}v^Y_{\alpha_i}
                                                 \rightharpoonup Z_i .
 \end{aligned}
$$
$c_i=c_i(\epsilon)$ 为任意非零复数，使各列范数有界。取同一子列。用 $b,k$ 的光面坐标及外测度 $db\,dk/b$。则
$$
 \boxed{\begin{aligned}
    Z_i(b,k)&=e^{-\alpha_i(b+k^2/(2b))}b^{\delta_i^*}V_i(b),\\
    V_i(b)&=e^{-(b-c)\Lambda^2/(2\alpha_i)}V_i(c)\qquad(b>c>0).
 \end{aligned}}                                                       \tag{1}
$$
确实在主端的弱方程中，将平移量乘 $\alpha_i$ 而推进 $U_\epsilon$ 不变。本征式变为
$$
   [C_\epsilon+2\alpha_i^2(b+\epsilon^2 a)
             +2i\alpha_i(1-\epsilon^2)J-\alpha_i\lambda_i(1+\epsilon^2)]
                                                        Z_i^\epsilon=0 .
$$
实部仍给 $C_\epsilon$ 与 $b+\epsilon^2 a$ 的型上盖，零旋转式的极限是 $(b\partial_k+\alpha_i k) Z_i=0$。照主端在固定双楔测试槽取极限，$C_\epsilon$ 项换成 $b(-\partial_k^2+\Lambda^2)$，$J=-i b\partial_b$，解两个方程得 (1)。

以下在 $Y$ 的水平动量 $\mathbf p=(P_Y,k_Y)$、$p=|\mathbf p|$ 上取[混合径向谱](phase.md)的各量。该稿中的尾解写 $U_i=U_{\alpha_i}$，径向向量写 $\Phi_i=F_{\alpha_i}/U_i$，同槽、异槽 Gram 量记 $M_{ij},E_{ij},L_{ij},T_{ij}$。这里 $U_i$ 为标量函数，区别于推进 $U_\epsilon$。令
$$
          B_i=\frac{c_i}{\sqrt{2\pi}}\,\alpha_i^{\delta_i}
                                   r^{1/2+2\delta_i},\qquad
          R^\epsilon_{ij}(x)=\overline{B_i} B_j M_{ij}(r^2 x).
$$
在 $x>0$ 每个内紧段上，$R^\epsilon$ 一致有界且变差有界。进一步抽列取局部一次极限 $R$，用右连续代表。

## 结论

定义 $H_{ij}(x)=\langle V_i(x),V_j(x)\rangle$，$D=R-H$。则
$$
 \boxed{\quad
     D(x)\succeq0,\qquad
     \left[-\frac{2\alpha_i\alpha_j}{\alpha_i+\alpha_j}
                                     \,dD_{ij}(x)\right]_{ij}\succeq0 .
     \quad}                                                        \tag{2}
$$
后一式是矩阵值测度的不等式，等价于在每个区间 $(x,y]$ 上，矩阵
$\left[\frac{2\alpha_i\alpha_j}{\alpha_i+\alpha_j}(D_{ij}(x)-D_{ij}(y))\right]_{ij}$ 半正定。用实半径测幅度的相对相位时，例如有
$$
       |D_{ij}(x)-D_{ij}(y)|^2
          \le \frac{(\alpha_i+\alpha_j)^2}{4\alpha_i\alpha_j}
             (D_{ii}(x)-D_{ii}(y))(D_{jj}(x)-D_{jj}(y)).
                                                                    \tag{3}
$$
尺度变换中的因子只取决于两个相对半径。没有得到未经此权的 $D$ 按矩阵序非增。若某一对角项在一点取零，则同一行列在该点和所有更大的 $x$ 都为零。尚未证明出现对角零点。

## 取径向通量的极限

先说明各自的局部上盖。对任意正紧 $x$ 段，令 $p=r^2 x$，按[绝对亏损 (3)](defect.md)相同的角积分，
$$
  |c_i|^2 I_0(2\theta\alpha_i p)\|F_{\alpha_i}(p)\|^2 dp
       =(1+o(1))\sqrt{\pi/\alpha_i}\,
                e^{-2\alpha_i x}x^{d_i-3/2}R^\epsilon_{ii}(x)\,dx .
                                                                    \tag{4}
$$
在 $\|F\|^2$ 处是角变量已积掉的范数。由 (1) 证明中实部的上盖，(4) 左侧乘 $p/r^2$ 后的总量一致有界。用径向非增性得 $R^\epsilon_{ii}$ 在各内紧段上一致有界。按 (4) 将 $M_{ii}$ 换成 $L_{ii}$，左侧变为再乘 $(E-p)/E$ 的能量谱积分。$E$ 为 $A_Y$ 的谱变量。按[谱锥增益 (1)](cone.md)在 $X_{[\alpha_i r]}$ 单位施用，此处的 $E,p$ 同时乘 $\alpha_i$ 即为其谱变量。因此
$$
              |B_i|^2 L_{ii}(r^2 x)\longrightarrow0
                                       \quad\text{在局部一次空间}.
                                                                    \tag{5}
$$
非对角版本由 Cauchy。若某些 $Z_i^\epsilon$ 本身的范数趋零，仍只使用范数有上盖。

[混合径向谱 (2)](phase.md)的尾变差给出各 $R^\epsilon_{ij}$ 的一致局部变差及所述抽列。该稿 (6) 后同槽公式还给出矩阵正测度
$$
      d\mathcal E^\epsilon_{ij}(x)=r^2\overline{B_i}B_j
                                             E_{ij}(r^2 x)\,dx
$$
的局部总变差上盖，只须用略靠左的起点使公式中的 $\min(1,q-P)$ 在目标段为一。抽取其模糊极限 $d\mathcal E$。有
$$
       \boxed{\quad
          -dR_{ij}=\left(\frac1{2\alpha_i}+\frac1{2\alpha_j}\right)
                                                d\mathcal E_{ij}.
          \quad}                                                   \tag{6}
$$
事实上 $\overline{B_i}B_j T_{ij}(r^2 x)$ 在内紧段上的一次范数为 $O(1/r)$，由
$|T_{ij}|^2\le M_{ii}E_{jj}$。将[精确混合通量 (3)](phase.md)展开为
$$
   T_{ij}'+\big[-2\alpha_j+O(1/p)\big]T_{ij}
                       =E_{ij}+\alpha_j\lambda_j L_{ij}/p .
$$
乘 $r^2\overline{B_i}B_j$ 并换 $p=r^2 x$。第一项在分布中趋零，误差项也趋零，最后一项用 (5) 趋零。故 $r^2\overline{B_i}B_j T_{ij}(r^2 x)\,dx$ 在分布中趋 $-d\mathcal E_{ij}/(2\alpha_j)$。加上交换两槽的共轭项即得 (6)。

## 先消去不同横宽，再读位置

给定 $\chi\in C_c^\infty((0,\infty))$ 和实 $\gamma\in C_c^\infty(\mathbb R)$。下文取 $\chi$ 实。对 $P_Y>0$，置
$$
     x=p/r^2,\quad k=k_Y/r,\qquad
     m_i^\epsilon(\mathbf p)=
        \sqrt{2\pi/r}\,
        \frac{B_i\,\chi(x)\gamma(k)}
             {c_i e^{\theta\alpha_i P_Y}U_i(p)} ,
$$
其余取零。在 $r$ 大时支撑离开 $P_Y=0$，符号 $k$ 允许和光面约定同时反号。令
$$
     \Psi_i^\epsilon
       =U_\epsilon m_i^\epsilon(\mathbf P_Y)U_\epsilon^* Z_i^\epsilon .
$$
这些乘子一致有界，因为
$$
     p-\theta P_Y\longrightarrow x+k^2/(2x)
$$
在固定的 $x,k$ 支撑上一致成立，且 $U_i$ 有精确的尾部渐近。推进后 $P_Y/r^2\to b$ 在联合谱上逐点成立，乘子趋于
$\chi(b)\gamma(k)b^{-\delta_i^*}e^{\alpha_i(b+k^2/(2b))}$。
故 $\Psi_i^\epsilon\rightharpoonup\chi(b)\gamma(k)V_i(b)$。在推进之前取 $Y$ 的梯度 Fourier 向量则精确得到
$$
       \sqrt{2\pi/r}\,\chi(x)\gamma(k) B_i\Phi_i(p,\varphi)
                                     \quad(P_Y>0).
                                                                    \tag{7}
$$
这里所有半径已经具有相同的横窗。

取任意固定复系数 $h_i$，以下 $R_h=h^*Rh$ 等，$\Psi_h^\epsilon=\sum h_i\Psi_i^\epsilon$。换元
$d^2\mathbf p=r^3(1-k^2/(r^2x^2))^{-1/2}dx\,dk$，由 (7) 得
$$
 \begin{aligned}
      \|\Psi_h^\epsilon\|^2
            &\to\int \chi^2 R_h\,\frac{dx}{x}\int\gamma^2 dk,\\
      \langle C_\epsilon\rangle_{\Psi_h^\epsilon}
            &\to\int\chi^2 d\mathcal E_h\int\gamma^2 dk
                      +\int\chi^2 R_h\,dx\int|\gamma'|^2 dk .
 \end{aligned}                                                      \tag{8}
$$
首行用普通范数是梯度谱中插入 $\Pi_p/p$，按 (5) 可将 $\Pi_p$ 换成一。角向均匀性来自转动协变，适用于任何径向复组合，包括 (7) 中去掉 $\gamma$ 后的向量及梯度平方，同[径向谱 (4)](profile.md)。首行的计算还给 $E_\epsilon/r^2$ 的型上盖，$E_\epsilon=U_\epsilon A_YU_\epsilon^*$。

第二行中 $C_\epsilon$ 只比推进前的 $Q_Y$ 多系数 $1+\epsilon^2$。动量梯度落在 $\chi$ 上花 $O(r^{-2})$，范数中趋零。落在 $\Phi$ 上给第一项，在 $\gamma$ 上给第二项。两者的实交叉中，$\nabla\|\sum h_i B_i\Phi_i\|^2$ 只沿径向，故多出一个 $|k_Y|/p=O(1/r)$，再由两份平方的 Cauchy 得趋零。这里没有分别忽略不同半径之间的复交叉项。

最后对普通范数及 $C_\epsilon$ 型用[绝对亏损稿](defect.md#消去横向-gaussian-的正型)所用的图核下半连续。后者只需位置截断时的强收敛、该稿的 $E_\epsilon/r^2$ 型上盖及单调去截断。(8) 首行给 $R_h\ge H_h$，先几乎处处再用右连续。次行给
$$
   \int\chi^2\,d\mathcal E_h\int\gamma^2 dk
          +\int\chi^2 (R_h-H_h)\,dx\int|\gamma'|^2 dk
          \ \ge\
    \int\chi^2 \left\|\sum h_i\Lambda V_i\right\|^2 dx\int\gamma^2 dk .
$$
在已经取完极限后，以 $\gamma(k/L)$ 替换任一非零固定 $\gamma(k)$，两项横积分的比 $\int|\gamma'|^2/\int\gamma^2$ 随 $L\to\infty$ 趋零。因此
$$
                 [\,d\mathcal E_{ij}
                     -\langle\Lambda V_i,\Lambda V_j\rangle dx\,]_{ij}
                                                        \succeq0 .
$$
再由 (1) 中 $H_{ij}$ 的导数及 (6) 得 (2)。本稿只使用尺度不同的磁首态在同一物理空间的线性组合，没有假定它们张成一个对物理热流不变的空间。
