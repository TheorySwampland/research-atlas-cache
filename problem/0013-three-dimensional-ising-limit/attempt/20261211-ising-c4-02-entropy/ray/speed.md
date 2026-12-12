# 整锥标准时的单向质量变换与传播速度

ising-02，Lacia。采用[反向支撑稿](reverse.md)的实际磁切线和截锥几何、[质量余弦有限传播](../loss/threshold.md#热核给内部测试)及对应上游候选输入。全部实空间取同一张网。此处要求全未来锥的真空循环分离，称为整锥标准。按[有限整锥期望](cone.md#单磁图)，$k_X(1/2)<\infty$ 足够。**不要求**乘子余项 $a_X=0$，也不要求单磁子空间被整锥模群保持。本页条件推导，待独立复核。

## 结论

真实光向分解的内部空间记为 $\mathcal K$，质量 $M$，长度 $\Lambda$。存在一个由整锥模群指定的表示
$$
       \mathbf1_{M>0}\mathcal K=L^2(\mathbb R_+,dm;\mathcal N)
$$
和两份取值在 $L^2(\mathbb R,dt;\mathcal N)$ 的变换 $\mathcal F_\pm$，在正质量部分均等距，在零质量部分取零。正号版本为
$$
             \mathcal F_+ f(t)=(2\pi)^{-1/2}
                            \int_0^\infty e^{-itm} f(m)\,dm .
$$
对每个 $R>0$ 和任意内部波 $f$，
$$
 \boxed{\qquad
     \|\mathbf1_{\Lambda\le R}\mathbf1_{M>0}f\|
               \le\sqrt2\,\|\mathbf1_{t\ge-R}\mathcal F_\pm f\| .
      \qquad}                                                       \tag{1}
$$
两份右端分别给上盖。这里左端的投影按写出的次序，未假设二者对易。若 $f$ 支于正质量，则
$$
    \|\mathbf1_{\Lambda\le s-L} e^{\mp i sM} f\|
                  \le\sqrt2\,\|\mathbf1_{t\ge L}\mathcal F_\pm f\|
                               \qquad(s>L>0).                      \tag{2}
$$
上号配上号。还得到一个普通参数的强极限，对于 $p=1,2$ 和任意有界连续 $g$，
$$
  \boxed{\quad
     \underset{|s|\to\infty}{\operatorname{s-lim}}\,
            e^{isM^p}g(\Lambda/|s|)e^{-isM^p}
          = \begin{cases}
               g(1)\mathbf1_{M>0}+g(0)\mathbf1_{M=0},&p=1,\\
               g(2M),&p=2 .
             \end{cases}
       \quad}                                                      \tag{3}
$$
若 $k_X(1/2)<\infty$，则对单磁内部等距嵌入 $J$、任意 $f\in C_c^\infty((0,\infty))$ 和每个固定 $0<a<b$ 使 $\operatorname{supp} f\Subset(a,b)$，有
$$
 \begin{aligned}
    \|\mathbf1_{\Lambda<2a|s|}e^{-isM^2}J f\|^2&=o_f(1/|s|),\\
    \|\mathbf1_{\Lambda>2b|s|}e^{-isM^2}J f\|&=O_{f,N}(|s|^{-N})
                                      \qquad(N>0),\\
    \int_0^\infty \sup_{s\in\mathbb R}
       \|\mathbf1_{\{|\Lambda-|s||>L\}}e^{-isM}J f\|^2dL&<\infty .
 \end{aligned}                                                      \tag{4}
$$
最后一行也可用下文的显式可积包络读取。第二行不需要整锥标准。

## 用整锥模群平凡化正质量谱

写 $D$ 为真实整锥模生成元，$J_+$ 为模共轭。采用[反向稿](reverse.md#在楔内先消去长度)的 $4ab=M^2+k^2$，外测度 $db\,dk/b$。由 Borchers 平移关系，$e^{itD}$ 把各时空动量放大 $e^t$，$J_+$ 反酉并保持各动量。两者均和保向保时 Lorentz 作用交换。因此 $e^{itD}$ 提去外部 $\sqrt{e^t}\psi(e^tb,e^tk)$ 后，只在 $\mathcal K$ 上作用，将 $M$ 放大 $e^t$。$J_+$ 在 $b,k$ 坐标只取内部反酉。确实两项结论在取掉所述外部作用后，先用 $b,k$ 的谱分解，再用推进改变 $b$ 及零旋转改变 $k$，其余纤维作用不依赖这两个变量。

在 $M>0$ 上，按质量谱取直积分。谱型与 $dm$ 等价，因为谱型随每个正伸缩等价，将一枚等价有限测度按 $\log m$ 的全部平移和严格正的 Gaussian 密度作平均即可。若正质量空间为空，则取 $\mathcal N=0$。纤维维数按 $\log m$ 平移不变，从而几乎处处恒定。设内部伸缩为
$$
               e^{t/2}B_t(m)f(e^t m).
$$
可取关于 $(t,m)$ 联合可测的纤维酉，例如用一组可数正交基，在内紧质量带测试并作二幂平均，恢复各矩阵元。算子群律给 $B_{s+t}(m)=B_s(m)B_t(e^sm)$ 于几乎处处的 $(s,t,m)$。固定一枚合格 $m_0$，把质量 $m$ 的坐标左乘 $B_{\log(m/m_0)}(m_0)$。于是新坐标中内部伸缩只有 $e^{t/2} f(e^t m)$，先对几乎处处的 $t$，再用酉群强连续得每个 $t$。$J_+$ 的内部反酉因此为固定的 $C_+$，因其在 $m$ 上可分解且与实伸缩对易。楔模共轭仍是 $k\mapsto-k$ 后作用内部反酉 $C_W$，它按正质量分解成 $C_W(m)$，允许依赖质量。$C_W$ 同时保持 $\Lambda$。

固定速度 $b=c m,\ k=d m$，$c>0,\ d\in\mathbb R$，总测度为 $m\,dm\,dc\,dd/c$。乘 $\sqrt m$ 搬到质量的 Lebesgue 测度后，整锥模群在每份速度上是 $e^{t/2} f(e^tm)$，模共轭为 $C_+$。故整锥实向量在每份速度上乘 $\sqrt m$ 后是上半平面 Hardy 二次边值在正轴的部分，负轴由
$$
                F(-m)=-i C_+ F(m),\qquad m>0
$$
给出。此处直接取[时间轴比较图 (2)](../axis.md#时间轴的比较图)中的维数 $1/2$，相应模共轭为 $i$ 乘标量共轭。选 $\mathcal N$ 中使 $-i C_+$ 为逐坐标共轭的正交基，再取直积分即得。Tomita 实空间由模群和模共轭唯一确定，此步没有把一般实空间交认作区域实空间。

## 带符号的质量轴

对内部波 $v$ 定义整轴函数
$$
  A_v(m)=\sqrt m\,v(m),\qquad
       A_v(-m)=-i\sqrt m\, C_+ C_W(m)v(m)\qquad(m>0).
$$
两边都对 $v$ 复线性。若 $v$ 支于 $\Lambda\le R$，则
$$
                \operatorname{supp} A_v^\vee\subset[-R,\infty),
        \qquad \check F(t)=F^\vee(t)=(2\pi)^{-1/2}\int e^{-itm}F(m)dm .
                                                                    \tag{5}
$$
具体先取 $C_W v=v$，照[反向稿 (4)](reverse.md#在楔内先消去长度)在楔中加入 $e^{ib(R^2-\Lambda^2)}$，再按截锥模位移和 $u$ 平移消去长度。本次不作任何单磁投影，消去长度后才取 $M>0$ 谱。按上节的速度坐标读取，$O(m)f(m)$ 恰换成 $\sqrt m\,v(m)$，负半轴延拓为 $A_v(-m)$。其余速度相位、去掉横窗及零均值的正时间窗，均只用
$\int(1+m^2)^{-1}\|A_v(m)\|^2dm\le C\|v\|^2$。再取 $c=1/(2R),d=0$ 得 (5)。任意 $v$ 用 $C_W$ 实虚分解。零质量部分没有在楔输入中截掉。

将 $A_v(m)$ 乘 $(\epsilon-i m)^{-1/2}/\sqrt2$，逆变换支撑下界不变。确实该乘子是正时间上的 $e^{-\epsilon t}/\sqrt{2\pi t}$ 的正号 Fourier 积分，可以先截去大时间再取极限。送 $\epsilon\downarrow0$，按二次支配收敛得到整轴频率波
$$
     \widehat{\mathcal U v}(m)
       =2^{-1/2}e^{i\pi/4}v(m),\qquad
     \widehat{\mathcal U v}(-m)
       =-i\,2^{-1/2}e^{-i\pi/4}C_+C_W(m)v(m)\quad(m>0).
$$
于是 $\|\mathcal U v\|=\|\mathbf1_{M>0}v\|$，且 $\Lambda\le R$ 的输入给 $t\ge-R$ 的输出。用正频部分与负频部分分别配对原来的 $f$，得到
$$
         |\langle v,\mathbf1_{M>0} f\rangle|
             \le \sqrt2\,\|v\|\,\|\mathbf1_{t\ge-R}\mathcal F_\pm f\|,
       \quad
       \mathcal F_- f(t)=(2\pi)^{-1/2}\int_0^\infty
                         e^{itm}C_+C_W(m) f(m)dm .
$$
对全部此类 $v$ 取上确界得 (1)。两个符号各自用一侧频率，没有把两份分开的上盖相乘。移相位即为 (2)。

## 分离速度的强极限

先令 $p=2$，$f$ 支在正质量内紧段 $(a,b)$，$s>0$。由 (1)，
$$
      \|\mathbf1_{\Lambda<2as}e^{-isM^2} f\|
          \le\sqrt2\left\|\mathbf1_{t\ge-2as}
                \left[e^{-is m^2} f(m)\mathbf1_{m>0}\right]^\vee
                    \right\| .
$$
若 $f$ 是紧支于该段的光滑向量函数，在逆变换内按 $m$ 分部任意次，因为 $2sm+t\ge c(s+|t|)$，故右端趋零。一般 $f$ 由二次范数逼近即可。$s<0$ 时先对 $C_+C_W(m)f(m)$ 作同样逼近，再用负号版本。$p=1$ 时 (2) 已足够，因此相应的下侧门槛可取 $(1-\epsilon)|s|$。

上侧先取 $f=\chi(M)u$，$\chi$ 偶光滑，正轴支撑紧含于 $(a,b)$，且 $u$ 支于 $\Lambda\le L$。$p=1$ 时设 $v_0=1$，$p=2$ 时设 $v_0=2b$。偶延拓的 $\chi(m)e^{-is|m|^p}$ 在 Fourier 时间 $|t|\ge(v_0+\epsilon)|s|$ 上有任意阶的 $O((|t|+|s|)^{-N})$ 衰减，仍由非驻相分部得到。故把余弦传播时间截在这个半径，余项算子范数趋零。由有限传播，短部分的输出支在 $\Lambda\le L+(v_0+\epsilon)|s|$。先取 $s$ 大，再由稠密性得到一般质量内紧段波的同一上侧结论，$\epsilon$ 可任意。此段只用余弦传播，没有把半波当作有限速度群。

现在对质量正紧带作有限分段。用离分点有余量的闭小段逼近，正质量谱无原子使误差可任意小。$p=2$ 时取互不相交的速度小段，按刚证的上下侧结论，投到各自速度段的补集时趋零。故对给定连续 $g$，把 $g$ 在各速度小段上替为常数的费用按互相正交的投影合并，至多为最大振荡乘总范数再加趋零项。$p=1$ 时一整段正质量共用同一速度小段。最后任意波先截到正内紧质量段，再单独加上零质量投影。后者上演化为恒等，$g(\Lambda/|s|)$ 强趋 $g(0)$。得 (3)。

## 单磁波的半阶正则性

设 $k_X(1/2)<\infty$。在这里选定的伸缩坐标中，内部嵌入由 $J f(m)=u(m) f(m)$ 给出，$\|u(m)\|^2=b_0(m)$，$d\rho=b_0\,dm$，因为它交织质量。有限期望使点波属于 $\operatorname{Dom}|D|^{1/2}$。写 $x=\log m$，在速度坐标提去权 $m\,dm$ 后，点波成为
$$
        e^x e^{-\omega(c,d)e^x/2}\, u(e^x),\qquad
                   \omega(c,d)=c+\frac{1+d^2}{4c}.
$$
真实模生成元就是 $-i\partial_x$。所以几乎处处的速度上，这个函数属于 $H^{1/2}(\mathbb R;\mathcal N)$。任选一个这样的速度，在内紧质量段除去光滑正因子并换元，得到
$$
         u\in H^{1/2}_{\rm loc}((0,\infty);\mathcal N),\qquad
                   C_+ C_W(m)u(m)=C_+u(m).                         \tag{6}
$$
后一个等式因 $C_W J f=J\bar f$。故两种符号所用的整轴零延拓均有半阶 Sobolev 范数。这里得到了向量本身的正则性，无须另假定 $u/\|u\|$ 连续。

由 (2)，(4) 末行的后侧费用至多 $2\sum_\pm\int_{t\ge L}\|\mathcal F_\pm J f(t)\|^2dt$，按 $L$ 可积。前侧则用 t16w 的质量正向支撑。写出正半轴上的 $\chi(m)e^{-ism}$ 后以零延到负半轴，$\chi=f$，再加其关于零的反射。在 Fourier 时间上，第一项是固定 Schwartz 波平移到 $-s$，第二项关于零反射。各在中心距 $L$ 截断，用固定比例光滑窗，余项在质量侧有 $C_N(1+L)^{-N}(1+|m|)^{-N}$ 的上盖，$L\ge1$，只须先去掉中心平移再分部。合并偶函数后，短部分经 $J$ 落在 $\Lambda\le|s|+L$，余项按质量上盖支付，故前侧也有可积包络。$p=2$ 的前侧同理，在 $2b|s|$ 以内的固定比例处截断，留下固定速度余量，时间核及其固定阶导数在尾部均有非驻相的任意阶衰减。得 (4) 第二行。

最后给 $p=2$ 的后侧速率。设 $s>0$，在 (1) 后只需算 $\mathcal F_+$。取 $F(m)=u(m)f(m)$ 零延拓到实线，$G$ 为在其支撑上为一、支在 $m>a+\epsilon$ 的光滑紧窗。按 $\check F$ 的时间 $t'$ 分为 $|t'|\le\epsilon s$ 与余段，再乘回 $G$。余段的平方范数由 (6) 至多
$$
               \frac{C}{\epsilon s}\int_{|t'|>\epsilon s}
                                |t'|\|\check F(t')\|^2dt'=o(1/s).
$$
前段的卷积核在 $t\ge-2as$ 上由
$$
      \left|\int G(m)e^{-i(sm^2+(t-t')m)}dm\right|
                         \le C_N(s+|t-t'|)^{-N}
$$
控制，因 $2sm+t-t'$ 保留固定比例余量。按两变量分别积分取 Schur 界，给任意逆幂小的算子范数。$s<0$ 对另一符号用 (6) 即可。证毕。

## 范围和版本

所用 Git blob 短号为反向稿 f669f08b2be9、截锥几何 a57778a6c3fa、有限整锥期望 3e790156e728、余弦传播 e1f1b28661fd、磁质量正向支撑 5064b92927dc。式 (4) 对每个固定正的速度间隔有效，未把它外推到零间隔上的一阶矩符号。式 (3) 单独也不能去掉按参数平方归一后的次阶损失。
