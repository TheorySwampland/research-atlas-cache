# 两份长度上的一阶局域性和 Mellin 铅笔

Lacia。采用[等距的一阶式 (a)、(1)–(5)](transport.md)、[整数速度 (1)–(5)](integer.md)、12 [长度纤维 (2)][fiber]及各自候选前提。首节逐实际切线适用，其后作[磁逆权 (1)–(3)](../disk/inverse.md)的直积分。采用对数长度 $x=\log R$ 上的 Lebesgue 表示，Mellin 变换即 Fourier 核 $e^{-ipx}$。标记 $R_\pm$ 对应上限 $j,j-1$ 的真实交长度，$j\ge1$ 固定。仍记 $I$ 为原包含，$W$ 为[两层匹配](match.md)的部分等距。

## 一份输出，两种输入

用
$$
 \begin{gathered}
   D_\pm=M\sqrt{1-S^2/j^2}\big|_{H_\pm},
       \qquad d_\pm=T_\pm-X_\pm^2/j^2,\\
   C=\sqrt{d_+}-W\sqrt{d_-}I^*,\qquad
   P=\mathbf1_{\mathcal G},\qquad
   B_+=P\sqrt{d_+},\qquad B_-=P W\sqrt{d_-},\\
   \mathcal L_-=\mathcal U^*D_-,
                 \qquad \mathcal L_+=\mathcal U^*D_- I^* .
 \end{gathered}
$$
$P$ 指到 $C$ 的 $R_+$ 循环空间 $\mathcal G$ 的正交投影，$\mathcal U:\mathcal G\to H_-$ 为 12 的等距。$B_\pm$ 交织各自输入长度和输出 $R_+|_{\mathcal G}$。特别
$B_+-B_- I^*=C$。高带使用 $\operatorname{Dom} D_+$，允许最高两行是任意普通向量。$D_+=I D_- I^*$，在高带上按零延拓。记 $f_\pm=f(R_\pm)$。

两份输入均有
$$
 \boxed{\begin{aligned}
     \mathcal L_\pm f_\pm
           &=f_+\mathcal L_\pm-f_+' B_\pm
                     &&\text{在 }\operatorname{Dom}D_\pm,\\
     \mathcal L_\pm f_\pm z_{R,\pm}
           &=-f_+' B_\pm z_{R,\pm}
                   &&\big(\operatorname{supp}f\cap[0,\infty)
                                               \subset[0,R)\big).
 \end{aligned}}                                                      \tag{1}
$$
窗先取光滑紧支。低带为[一阶式 (3)、(5)](transport.md)，高带首行把该稿 (a) 乘 $\mathcal U^*$ 并代入低带式即得，次行同稿 (5)。高带的 $D_+$ 图合法，因为 (a) 直接给 $D_- I^* f_+$ 在该图的连续性。对两带还都有
$$
     \|D_\pm f_\pm u\|\le C_f(\|D_\pm u\|+\|u\|).
$$
在实相位 $f=e^{ig}$、$g$ 光滑紧支时可取
$\big|\|D_\pm f_\pm u\|-\|D_\pm u\|\big|\le\|g'\|_\infty\|u\|$。
确实在两带先用整数稿的质量与转动式相减，有
$\tfrac12[g_\pm,[D_\pm^2,g_\pm]]=(g_\pm')^2 d_\pm$。高带可先用质量图，再用大质量谱截断逼近 $D_+$ 图，或直接对 $2(1-S^2/j^2)(1-\cos(tM))/t^2$ 使用传播和差分核。对 $e^{isg}$ 的型随 $s$ 是非负二次式，给根号差界。

## 伸缩与角域

在逆权 $\tau$ 上取酉伸缩
$$
       (U_s v)_X=e^{-ds}g_X(e^s)^{-1}
                           T_{e^s,X}\,v_{\sigma_s X}.
$$
由[逆权式 (1)](../disk/inverse.md)即为等距，且有群律。按该稿物理单位变换，
$$
       R_\pm U_s=e^s U_s R_\pm,\qquad
       D_\pm U_s=e^{-s} U_s D_\pm .
$$
$T_\pm,X_\pm$ 与伸缩对易，由相位定义即可。$I$ 保伸缩，$W$ 用匹配式的相位极限，$\mathcal U$ 用 (a) 中 $f$ 的尺度变换及循环定义，亦各自交织伸缩。特别 $P$ 与伸缩对易。长度无零核，因为对应交谱包含于原零长度核。故各带和 $\mathcal G$ 可取
$$
   L^2(\mathbb R_x;\mathcal N_\pm),\qquad
   L^2(\mathbb R_x;\mathcal N_{\mathcal G}),\qquad
       (U_s v)(x)=v(x-s),\qquad R=e^x .
$$
这里按谱和平移的通常平凡化，如 08 [径向联络稿][connection]。群的强连续性可由可测酉群及可分性取出。$B_\pm$ 在此为固定角算子。$I$ 则在 Fourier 侧为等距乘子 $V(p):\mathcal N_-\to\mathcal N_+$，$p$ 实。

取非零实 $\chi\in C_c^\infty(\mathbb R)$，写 $\chi_l(x)=\chi(x-l)$。每一带定义角图
$$
      \mathcal E_\pm=\{a\in\mathcal N_\pm:
                  \chi(x)a\in\operatorname{Dom}D_\pm\},\qquad
     \|a\|_{\mathcal E_\pm}^2=\|a\|^2+\|D_\pm(\chi a)\|^2 .
$$
这是 Hilbert 空间。定义与非零窗选择无关，范数等价。确实平移一份窗使其在一段小区间上离零，即可通过另一光滑窗乘法得到该区间内的任意光滑紧窗；对有限覆盖求和即可。对实 $p$，置
$$
        \|a\|_{\pm,p}^2=\|a\|^2+
                    \|D_\pm(\chi(x)e^{ipx}a)\|^2 .
$$
由相位根号差界，$\|a\|_{\pm,p}$ 与 $\|a\|_{\mathcal E_\pm}$ 之差的模至多 $C_\chi |p|\|a\|$，只须在 $\chi$ 的支撑上让相位角为 $px$。

定义全轴图 $\mathfrak E_\pm$，用下列两边相同的范数
$$
 \boxed{\quad
    \|u\|_{\mathfrak E_\pm}^2
      =\|u\|^2+\int_{\mathbb R}e^{2l}\|D_\pm(\chi_l u)\|^2\,dl
      =\int_{\mathbb R}\|\widehat u(p)\|_{\pm,p}^2\,dp .
       \quad}                                                       \tag{2}
$$
取酉 Fourier 规范，若被测向量不在相应域，范数取无穷。证明直接将 $\chi_l u$ 以 $U_{-l}$ 搬到 $\chi(x)u(x+l)$，其 $D_\pm$ 范数恰为 $e^l\|D_\pm(\chi_l u)\|$。对 $l$ 作 Fourier 变换，得到 $\chi(x)e^{ipx}\widehat u(p)$。闭图作 Plancherel 即证，也可先取 $D_\pm$ 的有界谱截断再单调取极限。左侧域包含任一紧对数窗内的 $D_\pm$ 图向量，故普通稠密。由右侧可见 $\mathcal E_\pm$ 在角空间中稠密。有限分片及乘法界还给，对 $\mathfrak E_\pm$ 向量，每个紧对数窗乘积都在相应 $D_\pm$ 图中。具体先取一组使 (2) 被积值有限的平移，覆盖每个所需紧段上 $\chi_l$ 离零的小片。

## 两图间的传递

$I:\mathfrak E_-\to\mathfrak E_+$ 和 $I^*:\mathfrak E_+\to\mathfrak E_-$ 都有界。具体对光滑紧对数窗写 $f(r)=\chi(\log r-l)$，由 (a)
$$
       D_- I^* f_+ v - D_- f_- I^* v
                                      =-\mathcal U f_+' C v .
$$
当 $v\in\mathfrak E_+$ 时，首项逐窗有定义，次项由上式给出；当 $v=Iu,\ u\in\mathfrak E_-$ 时反向使用。两种情况均无需 $v$ 全局在 $D_+$ 图，这是因为 (a) 给两窗之差在普通输入上的闭图等式。关键上盖是
$$
        \int e^{2l}\| f_+' C v\|^2 dl
                  = \left(\int e^{-2t}|\chi'(t)|^2 dt\right)\|Cv\|^2 .
$$
故按 (2) 取图范数，有所称两份有界性。在 Fourier 侧，几乎处处有
$$
 \boxed{\qquad
   \|V(p)a\|_{+,p}\le C_\chi\|a\|_{-,p},\qquad
   \|V(p)^*b\|_{-,p}\le C_\chi\|b\|_{+,p}.
       \qquad}                                                      \tag{3}
$$
确实先在频率紧段乘标量指标和可数角域稠密族，局部等价范数及闭性给逐点结论。特别这两份映射在固定角域的范数至多 $C_\chi'(1+|p|)$，更准确地可只在右侧普通范数前乘这份线性代价。

## 一次铅笔

存在连续算子 $A_\pm:\mathcal E_\pm\to\mathcal N_{\mathcal G}$。置
$$
       Q_\pm(z)=A_\pm-iz B_\pm .
$$
此处 $Q_\pm(z)$ 是一次角铅笔，不是物理二次荷。在相应全轴图上，
$$
   \boxed{\begin{aligned}
      \widehat{R_+\mathcal L_\pm u}(p)
                        &= Q_\pm(p)\widehat u(p),\\
      Q_+(p)V(p)&=Q_-(p),\qquad Q_-(p)V(p)^*=Q_+(p)
                                &&(p\text{ 实，几乎处处}).
   \end{aligned}}                                                    \tag{4}
$$
第一行的 $R_+\mathcal L_\pm$ 按以下局部拼接读取，因 $u$ 未必在全局 $D_\pm$ 图。在 $x$ 轴，(1) 的局部式给光滑紧窗 $\phi$ 下
$$
       R_+\mathcal L_\pm(\phi u)
           =\phi\,R_+\mathcal L_\pm u-\phi' B_\pm u .
$$
导数现在关于 $x$。左右可先取一份更大紧窗将 $u$ 送入 $D_\pm$ 图。若输入在一段为零，(1) 表明输出在该段也为零，故所选外窗无关。对常角向量 $a\in\mathcal E_\pm$，所得局部输出伸缩不变，必为常向量，定义为 $A_\pm a$。取一固定平台窗即可见角图有界性。

这份局部拼接给出从 $\mathfrak E_\pm$ 到普通输出的有界映射。确实将 $\phi=\chi_l$ 后用上式，第一项的输出支在 $x-l$ 紧段上，$R_+$ 代价至多 $C_\chi e^l$；另一项按 $\chi_l'$ 的二次范数控制。对 $l$ 积分即可。对每一份 $\chi(x)u(x+l)$ 在变量 $l$ 作 Fourier 变换，同 (2) 在图中合法。局部公式两端对应
$$
      \chi(x)e^{ipx}\widehat{R_+\mathcal L_\pm u}(p)
         = R_+\mathcal L_\pm(\chi e^{ipx}\widehat u(p))
                              +\chi'(x)e^{ipx}B_\pm\widehat u(p),
$$
右端恰为 $\chi(x)e^{ipx} Q_\pm(p)\widehat u(p)$。证第一行。

在 $\mathfrak E$ 图上，$R_+\mathcal L_+ I=R_+\mathcal L_-$ 及 $R_+\mathcal L_- I^*=R_+\mathcal L_+$ 仍精确成立。可在两端分别以同一 $\chi_l$ 作局部拼接，因 (a) 的差项乘 $\mathcal U^*$ 后正抵消 $B_+-B_- I^*=C$ 的导数项。于是 (2)–(3) 及频率分片给 (4) 第二行。此处只用两份角图间的连续算子，没有预设 $A_\pm$ 在普通角空间上闭或有共同的稠密伴随域。

## 半平面与磁系数

由 $I U_{r,j-1}\subset U_{r,j}$，$V$ 是上半平面有界全纯乘子的实边。也可直接采用同一符号的单侧传递。则 (3) 将 $V(z)$ 提升为 $\mathcal E_-\to\mathcal E_+$ 的全纯算子，$V(\bar z)^*$ 相应适用于下半面。确实先对 $V(z)/(z+i)^2$ 作 Poisson 积分，(3) 的角图上盖给有界的角图边值，普通空间中为原值，角图到普通空间的连续单射给唯一性。对角图对偶可由普通空间测试在对偶中稠密而得弱全纯，局部一致有界即为算子全纯。下半面同理。于是由 (4) 得
$$
 \boxed{\quad
      Q_+(z)V(z)=Q_-(z)\quad(\Im z>0),\qquad
      Q_-(z)V(\bar z)^*=Q_+(z)\quad(\Im z<0).
      \quad}                                                       \tag{5}
$$
可在每个半面除以无零的足够高次幂 $(z\pm i)^m$ 再作有界边值唯一性。

最后由逆权磁系数的伸缩律，$z_{R,\pm}(x)=\mathbf1_{e^x\le R}e^{\delta x}a_\pm$。确实 $U_s z_{R,\pm}=e^{-\delta s} z_{e^s R,\pm}$，且各有限上端截断相容。由[磁能量式 (3)](integer.md)和任一内窗截断，$a_\pm\in\mathcal E_\pm$。用 (1) 的第二行，
$$
        \boxed{\qquad
           (A_\pm-\delta B_\pm)a_\pm=0 .
             \qquad}                                               \tag{6}
$$
相邻包含的半轴压缩还给 $V(i\delta)^*a_+=a_-$，可直接在逆权下将同一磁系数与低层紧长度测试配对。因而 (5) 的第二式允许在 $z=-i\delta$ 及其邻域取角图导数。例如写 $V^\natural(z)=V(\bar z)^*$，则
$$
       Q_-(-i\delta)\,(V^\natural)'(-i\delta)a_+
                           = -i(B_+a_+-B_-a_-) .
$$

**边界。** (5) 在两个不同的开半面。未由此将 $V$ 穿过实线作算子延拓，也未将两侧的角图伴随替换成普通空间上的无界伴随。

[connection]: ../../20261211-ising-c4-08-even-spectrum/ward/connection.md
[fiber]: ../../20261212-ising-12-scale-flow/fiber.md
