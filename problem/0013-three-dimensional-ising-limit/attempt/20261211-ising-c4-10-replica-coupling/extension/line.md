# 共同磁波中一次长度乘法不出空间即足够

ising-10，Lacia。取题定临界原格实际切线的一份 02 [磁权概率](../../20261211-ising-c4-02-entropy/weight.md)。在相应的增广网使用 02 [参考磁波 (1)–(6)](../../20261211-ising-c4-02-entropy/scalar.md)、[长度乘子 (1)](../../20261211-ising-c4-02-entropy/loss/symbol.md)、[内部质量型 (1)–(3)](../../20261211-ising-c4-02-entropy/review/internal.md)、t16w [无零长度 (1)](../../20261211-conformal-locality/midpoint/exclude.md)及上游候选前提。本页不使用二次位置首态。回到全部格距的量词另见末节。

## 一枚窗

采用共同参考测度
$$
       d\rho(R)=c_\delta R^{2\delta-1}dR,\qquad 0<\delta<1/4 .
$$
在 02 的记号中磁维数为 $1/2+\delta$。将其普通 Lebesgue 空间按上式换元。$M,\Lambda$ 为内部非负质量和长度，$L=I\mathcal B^*$ 为从参考长度到共同内部空间的磁等距嵌入，其中 $I$ 在质量坐标中交织质量。$\mathcal B$ 是参考质量到长度的 Bessel 变换，$\mathcal B e^{-t m^2}=(2t)^{-\delta}e^{-R^2/(4t)}$。有
$$
        \mathbf1_{\Lambda>S} L\mathbf1_{R\le S}=0 .
$$
这里 $\operatorname{Ran}L$ 只许一枚**共同**的标量磁质量窗，不许随直积分纤维另选窗。

假如对某个 $\alpha>0$ 有
$$
   \boxed{\quad
      f\ne0,\quad f,\ R^\alpha f\in L^2(\rho),
            \qquad \Lambda^\alpha Lf \in\operatorname{Ran}L ,
   \quad}                                                          \tag{1}
$$
则
$$
     \boxed{\qquad \mathbf1_{\Lambda\le S}L=L\mathbf1_{R\le S}
                                \quad(S>0).\qquad}                  \tag{2}
$$
不预定 (1) 输出的带号磁窗，也没要求它是 $R^\alpha f$ 的像。反向由谱演算立即成立。

在证明中还得到，若共同磁长度乘子的值落在某条固定复直线上，便有 (2)。有效输入必须包括原质量型的径向双交换子。单凭长度支撑与伸缩交织，沿长度轴整体缩短一固定比例也符合。

## 从一次乘法到共线

把输入写在 $x=\log R$ 上，用
$$
         F(x)=\sqrt{c_\delta}\,e^{\delta x}f(e^x).
$$
同一坐标下真实长度为 $e^x$，伸缩为平移。按 02 [长度乘子 (1)](../../20261211-ising-c4-02-entropy/loss/symbol.md)，
$$
                   \widehat{Lf}(\xi)=m(\xi)\widehat F(\xi),
$$
其中输出已用真实长度的对数坐标。$m$ 在上半平面为可分 Hilbert 空间值全纯收缩，实边几乎处处范数一。这里用了无零长度。Fourier 核为 $e^{-i\xi x}$。对 $R^\alpha f\in L^2$ 有
$$
       \widehat{\Lambda^\alpha L f}(\xi)
                =m(\xi+i\alpha)\,\widehat{e^{\alpha x} F}(\xi).
                                                                    \tag{3}
$$
先对光滑紧支 $F$ 沿水平线移 Fourier 积分。乘子的范数至多一，窗在闭带内任意阶快降，实边按弱边值取极限。一般 $F$ 用两份加权范数同时逼近，靠 $e^{\alpha x}$ 的闭性即得。也可用长度支撑导出的图范数收缩。

因 $e^{\alpha x}F$ 非零，它的 Fourier 变换在一个正测度集上非零。由 (1)、(3)，$m(\xi+i\alpha)\wedge m(\xi)=0$ 在此集几乎处处成立。对各坐标二阶行列式作有界全纯函数的边界唯一性，得到
$$
                    m(z+i\alpha)\wedge m(z)=0
                            \qquad(\Im z>0).                       \tag{4}
$$
这里用的唯一性及下步零点条件可由同一初等事实看出。将半平面移到圆盘并把非零值放到圆心，Jensen 公式使有界非零函数的负对数圆均值一致有上盖。故径向边值不能在正测度集为零，且零点须满足圆盘 Blaschke 和有限。映回半平面即 $\sum_j\Im z_j/(1+|z_j|^2)<\infty$。

取 $z_0$ 避开所有 $m(z_0+i n\alpha)=0$ 的点，$n\ge0$。只需避开任一非零坐标的可数多列零点。由 (4)，各 $m(z_0+i n\alpha)$ 均与 $m(z_0)$ 共线。对任一消掉这条线的连续线性泛函，其作用于 $m$ 所得的全纯函数有这一整列零点，违反上述零点条件，除非恒零。故存在固定单位向量 $e$ 及标量全纯收缩 $h$，使 $m(z)=e h(z)$，实边 $|h|=1$ 几乎处处。

## 共线后的质量型收缩，包括近零常数

令 $W$ 在真实长度坐标中按固定向量 $e$ 等距嵌入，即 $Wf$ 在对数坐标为 $eF(x)$。有
$$
       \operatorname{Ran}W=\operatorname{Ran}L,\quad
       \Lambda W=W R,\qquad W=L T .
$$
$T$ 为酉，在对数坐标的乘子为 $\overline{h(\xi)}$，延到下半平面为 $h^\sharp(z)=\overline{h(\bar z)}$。记对数坐标上的算子为 $T_0$。由 (3) 的下半平面版本，
$$
       \widehat{e^{-x}T_0 G}(\xi)
                 =h^\sharp(\xi-i)\widehat{e^{-x}G}(\xi)
                        \quad(G,e^{-x}G\in L^2).                    \tag{5}
$$

参考径向质量型是
$$
       \mathcal E(f)=\|M L f\|^2=\int |f'(R)|^2d\rho(R)
             =\| e^{-x}(\partial_x-\delta)F\|_2^2 .                 \tag{6}
$$
对有限份 Gaussian 的线性组合由参考变换直接积分得到。其闭包为加权平方可积且有加权平方可积弱导数的整个空间。确实先截去无穷远，再把靠近零处换为常数。由于 $\int_0^1 R^{1-2\delta}dR<\infty$，该处有连续迹，取冻结区右端值即可，导数误差也趋零。常值区与外部用普通磨光衔接，得到光滑且近零常数、近无穷为零的函数。这类函数用 $t=e^{-R^2}$ 换元后，可按 $C^1[0,1]$ 用在零处消失的多项式逼近，值误差至多 $\epsilon t$，导数误差至多 $\epsilon$，故有质量图收敛。反向，Gaussian 在线性质量图中稠密，对正质量平方的 Laplace 变换用唯一性即可。由此识别 (6)，尤其没有加零迹条件。

对光滑紧支、允许近零常数的 $f$，令 $G=(\partial_x-\delta)F$。它支在对数轴紧段，且 $T_0$ 与分布导数交换。由 (5)–(6)，
$$
   \boxed{\quad
     \|MW f\|^2=\mathcal E(T f)
      =\int |h(\xi+i)|^2 |\widehat{e^{-x}G}(\xi)|^2
                                \frac{d\xi}{2\pi}
       \le\mathcal E(f).
   \quad}                                                          \tag{7}
$$
重要的是对导数后的 $G$ 使用 (5)。$e^{-x}F$ 本身在近零常数非零时不在二次空间。按闭包，(7) 的不等式扩到整个 (6) 型域。

## 差额局域化及消去

记 $\mathcal F(f)=\mathcal E(f)-\|MW f\|^2\ge0$。对任意实 $g\in C_c^\infty(0,\infty)$，
$$
                   \mathcal F(e^{it g}f)=\mathcal F(f)
                         \qquad(t\in\mathbb R).                    \tag{8}
$$
事实上参考导数给关于 $t$ 的二次多项式，二次项为 $\int |g'|^2 |f|^2 d\rho$。真实侧 $W(e^{it g}f)=e^{it g(\Lambda)} Wf$。按 02 [内部双对易子 (3)](../../20261211-ising-c4-02-entropy/review/internal.md)，$X=\Lambda^2$，$b(x)=g(\sqrt x)$ 在负半轴作零延拓，有
$$
 \|M e^{it b(X)}w\|^2
  =\|Mw\|^2 + t\,\ell_b(w) + 4t^2\langle w,X b'(X)^2 w\rangle .
$$
此式在 $w=W f$ 对上述紧支测试成立。可将 $b$ 的 Fourier 变换作积分，由原式的 $e^{iuX}$ 保共同图域和线性图增长得到
$\tfrac12[b(X),[M^2,b(X)]]=4X b'(X)^2$，再以相位演化积分两次。具体地，
$[e^{iuX},[M^2,e^{ivX}]]=-8uv\,X e^{i(u+v)X}$，由原共轭二次式作二重差。$4X b'(X)^2=g'(\Lambda)^2$，故两二次项相同。差额对所有实 $t$ 非负，一次项必为零。这就证明 (8)。

(8) 给的是零阶局域性。极化并微分可得 $\mathcal F(gf,h)=\mathcal F(f,gh)$，局部用在测试支撑等于一的截断可将配对写成作用于 $\bar f h$ 的一个非负势。下面不需先表示为测度，直接消去它。取 $\chi$ 光滑紧支于半闭轴，近零等于一，$\chi_T(R)=\chi(R/T)$。有
$$
                 \mathcal F(\chi_T)\le\mathcal E(\chi_T)
                          =T^{2\delta-2}\mathcal E(\chi)\to0 .
$$
对上述任意 $g$，当 $T$ 足够大时，$(e^{itg}-1)\chi_T=e^{itg}-1$。由半范数三角不等式及 (8)，
$$
                 \mathcal F(e^{itg}-1)^{1/2}
                          \le2\,\mathcal F(\chi_T)^{1/2}\to0 .
$$
除以 $|t|$ 再送 $t\to0$，用 $\mathcal F\le\mathcal E$ 得 $\mathcal F(g)=0$。在 (7) 中取任一非零这样的 $g$，其对应 $e^{-x}G$ 不为零。因此 $|h(\xi+i)|=1$ 在一个正测度集上成立。半平面**内部**取等，由最大模原理 $h$ 为模一常数。于是 $L$ 与 $W$ 只差常相位，证 (2)。

## 选回原题

(2) 给任何质量窗上的参考长度型等号。由 02 [截锥与对数条件](../../20261211-ising-c4-02-entropy/mellin.md)，该磁权概率的支撑内每条切线都有同一维数的尺度律，因为其 $D(\xi)$ 恒为零。若采用本端[末次返回 (1)–(2)](../orbit/entry.md)的附加条件，便只须在一个非空最小轨道上得到一份这样的概率和一枚 (1) 的窗。该处全部二点为同一纯幂，任意伸缩不变概率就是所需磁权。若不采用那项附加条件，则可在 02 各自指定的磁权支撑上应用本判据。本页没有把一份概率的支撑等同于全部实际切线。

尚未在原格证明 (1)。例如不同纤维上各自都有一枚残差很小的波，与本稿共同直积分中**同一枚**非零波满足精确关系之间仍须比较。
