# 非固定体端的球面扣热迹，除离散半径外不能来自无穷远

## 1　局部排除定理

固定任一非固定实际切线 $X$，固定物理单位。用 $\Pi_r$ 表球面预测，记
$$
          Z_r=\Pi_r\Theta(0),\qquad E_r=\Pi_r\epsilon(0),
          \qquad V_r=Z_r-\frac{\langle Z_r,E_r\rangle}{\|E_r\|^2}E_r .
$$
这里 $V_r$ 是向量，沿用[热混合稿](drift.md)的记号。$\mathcal W_{3+\eta}$ 取[全轨道 (2)、(7)](whole.md)定义，$0<\eta$ 足够小，使中心反演偶、翻号偶的这类相容荷必平移不变。$h_r(\omega)$ 记荷在半径 $r$ 的球面代表，小半径用相容性补足。沿用[分离模板第 4 节](area-loss.md)、[曲面制备 (4)](bentpatch.md)、[热曲率律](ijet.md)、[混合曲率 (1)](icross.md)及各自的候选前提。

**定理（纸面候选）。** 使下列条件成立的 $R>0$ 没有正有限聚点。
$$
       \exists\,\lambda_R\in\mathbb R,\quad
       \omega_R\in\mathcal W_{3+\eta},\qquad
       \omega_R(\epsilon)=0,\qquad
                   Z_R-\lambda_R E_R=h_R(\omega_R).                \tag{1}
$$
特别，$V_R$ 来自这类荷且荷杀热的半径在每个正紧区间内只有有限枚。允许**每一半径重新选择荷与系数**。结论不需要有不变概率，不要求 $X$ 的短端或长端避开固定集。若左边改用 $Z_R$ 本身且不要求荷杀热，则任何半径均不可能，见下一节。

## 2　守恒先确定唯一可疑的混合

取 (1) 中的荷作翻号和正交群平均，等式仍成立。于是它平移旋转不变，在 $S_{ij}=T_{ij}-\delta_{ij}\Theta/3$ 上为零。将球面条件与分离的磁词配对，得球面零泛函
$$
       G_R(A)=\langle(\Theta(0)-\lambda_R\epsilon(0))A\rangle
                    -\omega_R(A).
$$
确切地说，相容荷和中心预测都可由球面内侧恢复来测试球面窗，再去分离窗宽。[曲面制备 (4)](bentpatch.md)的局部逼近只用此种面片零条件。因此允许取单热和 $S_{nn}$。记 $b,f,K$ 如[绝对版第 2 节](iquotient.md)，并写
$$
    c=f/K,\qquad \mathcal L h(r)=h(r)+3r^{-3}\int_r^\infty s^2h(s)\,ds .
$$
由单热和[分离守恒的法向式](drift.md)分别得到
$$
         \lambda_R=c(R),\qquad
               \mathcal L b(R)-c(R)\mathcal L f(R)=0 .              \tag{2}
$$
若只试 $Z_R$ 本身，第二式直接给 $\mathcal L b(R)=0$，与 $b>0$ 矛盾，这一步不需 $\omega_R(\epsilon)=0$。

设有正有限聚点。$b,f,K$ 由平面反射正性有正半轴解析性，见[热混合 (7)](drift.md)的矩阵 Laplace 表示，分离上盖 $b\lesssim r^{-6}$ 和 $|f|\le\sqrt{bK}$ 足以使两个尾积分收敛。积分的导数局部解析，故 (2) 第二式延拓至全部半径。$b,K$ 严格正，所以 $f$ 无零点。取应力总符号使 $f>0$。由[热混合第 3 节](drift.md)的严格符号证明，$c'(r)<0$ 在整个正半轴成立。该步只用非固定端的分离反射 Gram 正定、无穷远衰减和 (2)，无需 $r^6 b$ 的正下盖。具体将 $\mathcal D=r\partial_r$、$H=\left(\begin{smallmatrix} b&f\\f&K\end{smallmatrix}\right)$ 代入，得
$$
       0>(1,-c)\,\mathcal D H\,(1,-c)^\top
                            =(\mathcal D c)(\mathcal L f-f) .
$$

## 3　同一个曲率系数被迫落在两个分离区间

在每个 (1) 成立的半径，$G_R(\epsilon(y))=f(|y|)-c(R)K(|y|)$。荷的共同平移导数为零，其余导数可移到远点。对这一族泛函同时应用[热曲率律](ijet.md)，得
$$
                 R\,c''(R)/c'(R)+2R\,K'(R)/K(R)=\tau_X .
$$
同样，由解析性在所有半径成立。法向一阶值 $c'(R)K(R)$ 在原集合上处处非零，故任取其中一个半径即满足[混合曲率 (1)](icross.md)的前提。于是
$$
              \tau_X\ \ge\ -1-2d_+ >-5 .                           \tag{3}
$$
另一方面积分常系数关系给 $-c'(r)K(r)^2=C r^{\tau_X}$，$C>0$。由于 $c>0$ 和 $K$ 的定比可比性，
$$
      r^{1+\tau_X}K(r)^{-2}\ \lesssim\ c(r)-c(2r)
             \ \le\ c(r)\ \le\ \sqrt{b(r)/K(r)}
             \ \lesssim\ r^{-3}K(r)^{-1/2}.
$$
送 $r\to\infty$，由 $K(r)\lesssim r^{-2d_-}$ 得
$$
                     \tau_X\le -4-3d_-<-7 .                        \tag{4}
$$
矛盾。证 (1)。这里两个区间有严格间隔，甚至没有用热幂接近其物理预言值。

## 4　两点约束即可定位例外半径

本证明还给出一份定位法。若 (2) 第二式的差非恒零，用其零点即可。若恒零，则 $c'\ne0$，写
$$
               \Psi(r)=r\,c''/c'+2r\,K'/K .
$$
所有候选半径都具有同一个 $\Psi$ 值，且该值在 $[-1-2d_+,-1-2d_-]$ 中。$\Psi$ 不可能恒等于这一区间的任意值。这里没有断言每个满足二点检验的半径真的能由远端荷表示。

以下两种用法须分开。没有扣热的 $Z_R$ 用 $S_{nn}$ 一次测试就足够。允许任意热泄漏时，才需要混合短弦给出的另一端指数。直接将两球壳之间的等号换成无穷远荷之前，还必须控制沿半径链的反向代价，见[单倍率稿](istep.md)和[三壳稿](iconvex.md)。
