# 首态的径向谱密度与单调余量

采用[平方余项 (1)](trap.md)、07 [水平乘子 (2)–(3)][profile]和主端[指数矩 (1)–(3)](../sphere/tube.md)的候选输入。二次位置型取最大域，$B=A+Q$，$A=D^*D$、$Q=D^*|y|^2D$。固定轴距一单位的实际切线 $Y$，$\lambda$ 为去常数首谱，$v$ 为其递增单位首态，$\lambda$ 在 $(1,\infty)$ 的共同紧段。用 t16v [共同图][domain]和 07 [单重性][simple]所给的真面实现。此处补上水平 Fourier 上盖中的单调量与全部非负余项。没有首谱恒定假设。

10 同时独立得到[精确通量 (1)–(3)][envelope]。该稿选精确的衰减解 $U$，下文选带指数修正的显式 $w$，在正开轴上给出可随虚移搬动的平方 (3)。两稿的径向密度相同，$R_Y=(U/w)^2 m_Y$ 在大 $p$ 上成立，比例为 $1+O(1/p)$。因此[绝对亏损](defect.md)的 $R_\epsilon$ 也可以用该稿的 $m_Y$ 定义。这里只比较这一步所用的规范和渐近。

## 径向密度

写 $\mathbf p=(P,k)$，$p=|\mathbf p|$，$\mathbf e=\mathbf p/p$。$F=\widehat{Dv}$ 的 Plancherel 单位选为 $p\,dp\,d\varphi/(2\pi)$，故 $A,Q$ 两个型分别是 $F,\nabla F$ 的平方积分。记
$$
 \begin{aligned}
      f(p)^2&=\int_0^{2\pi}\|F(p,\varphi)\|^2\frac{d\varphi}{2\pi},\\
      n(p)\,dp&=\langle v,\mathbf1_{p\in dp}v\rangle,\qquad
       p f(p)^2\,dp=\langle v,A\mathbf1_{p\in dp}v\rangle .
 \end{aligned}
$$
在 $p>0$ 上第一份谱测度有密度且 $0\le n\le f^2$，由 $A\ge p$ 及强对易。后文不需取原点密度。置
$$
   \delta=(\lambda-1)/2,\qquad
   w(p)=e^{-p}p^\delta e^{-c/p},\quad \rho=w'/w,\qquad
   R_Y(p)=\frac{f(p)^2}{w(p)^2}.
$$
选共同 $c>1+\sup\delta^2$，$p_0$ 充分大，$w$ 在 $p\ge p_0$ 用上述表达式，在其余部分平滑延拓为严格正的径向函数，近零为一。延拓在有界段取共同导数及倒数界。定义
$$
   E_w(p)=1-\lambda/p-\Delta w/w,\qquad
   D_w(p)=\int_0^{2\pi}
           \|\nabla F-\rho\mathbf e F\|^2\,\frac{d\varphi}{2\pi}.
$$
则
$$
 \boxed{\begin{aligned}
   \left(\tfrac12 p w^2 R_Y'\right)'
      &=pD_w+\lambda(f^2-n)+p E_w f^2,\\
   -\tfrac12 p w^2 R_Y'(p)
      &=\int_p^\infty
          [\,tD_w(t)+\lambda(f(t)^2-n(t))+t E_w(t)f(t)^2\,]\,dt
                                      &&(p\ge p_0).
 \end{aligned}}                                                    \tag{1}
$$
第一式用正开轴上的分布导数，第二式各项非负。$R_Y$ 有连续可微版本，在 $[p_0,\infty)$ 上非增，在 $[p_0+1,\infty)$ 上一致有界。尤其
$$
                    f(p)\le C p^\delta e^{-p}\qquad(p\ge p_0+1).
                                                                    \tag{2}
$$

证法是对本征式用实径向乘子 $\eta(p)v$ 作测试，$\eta$ 光滑紧支于正开轴。记 $h=f^2$。取实部，得
$$
      \left(\tfrac12 p h'\right)'
          =p\int\|\nabla F\|^2\frac{d\varphi}{2\pi}+p h-\lambda n .
$$
$F$ 属于一阶 Sobolev 空间，$h'$ 是局部可积的弱导数，由上式 $p h'$ 局部绝对连续。扣掉 $(p \rho h)'$ 即为 (1) 首式。计算
$$
         E_w=(2c-\delta^2)/p^2-(2\delta-1)c/p^3-c^2/p^4
                               \qquad(p\ge p_0),
$$
因而 $E_w\ge c_1/p^2$。在尾部 $\tfrac12 p w^2 R_Y'=\tfrac12 p h'-p\rho h$ 绝对可积，由 $F,\nabla F$ 二次可积和 $\rho$ 有界。它又非减，因此在无穷远趋零。得 (1) 次式及单调性。在 $[p_0,p_0+1]$ 上用 $\int p f^2 dp\le\lambda$ 和 $w$ 的共同正下界即得 (2)。

## 虚移后的同一平方

对 $0<\theta<1$，置
$$
          W(\mathbf p)=e^{\theta P}w(p),\qquad
          V_\theta(\mathbf p)=\Delta W/W
              =\Delta w/w+2\theta\rho P/p+\theta^2 .
$$
对 $B$ 型域中的任意向量 $\psi$，记 $F_\psi=\widehat{D\psi}$。则有非负型
$$
 \boxed{\quad
     \langle Q\rangle_\psi+\langle A V_\theta\rangle_\psi
        =\int\|\nabla F_\psi-F_\psi\nabla\log W\|^2
                                         \frac{d^2\mathbf p}{2\pi}.
        \quad}                                                      \tag{3}
$$
这里 $\langle\cdot\rangle_\psi$ 不除平方范数。由对数梯度与 $V_\theta$ 一致有界，可直接作一阶 Sobolev 分部积分。对 $\psi=e^{\theta P}v$，右边是
$$
             \int_0^\infty p\, I_0(2\theta p)D_w(p)\,dp,\qquad
          I_0(t)=\int_{-\pi}^{\pi}e^{t\cos\varphi}
                                                  \frac{d\varphi}{2\pi}.
                                                                    \tag{4}
$$
这里使用旋转协变，在随角度转回的标架里 $\|\nabla F-\rho\mathbf e F\|$ 只依赖 $p$。可用 10 [首态角尾 (4)–(5)][sector]采用的单点坐标实现，亦可在任一标架中由位置型与水平平移群在旋转下的协变性对乘子测试取得角向均匀性。具体地 $\nabla F$ 的平方密度是各位置一次矩向量在平移群中的谱密度之和，旋转保持此和，交叉项由 $\partial_p\|F\|^2$ 读取。平移乘子作用与 $F$ 的交织在正管宽内由[指数矩稿](../sphere/tube.md)的截断论证给出。

(1) 包含 $f^2-n$ 的锥损失。(3) 中的平方在大推进后还有一份可辨的长度能量，见[绝对亏损](defect.md)。

[profile]: ../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md
[domain]: ../../20261211-tangent-uniqueness/harnack/rotation/radial.md
[simple]: ../../20261211-ising-c4-07-radial-comparison/ground/strong.md
[sector]: ../../20261211-ising-c4-10-replica-coupling/orbit/sector.md
[envelope]: ../../20261211-ising-c4-10-replica-coupling/orbit/envelope.md
