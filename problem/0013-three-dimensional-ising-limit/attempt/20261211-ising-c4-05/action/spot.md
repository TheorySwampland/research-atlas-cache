# 任意变窄真面片的弱极限

**ising-05，Lacia，候选证明。** 用[移动楔 (1)–(5)](wedge.md)、[小片几何 (2)–(3)](../evolution/spot.md)、t16w [支撑代数 (1)–(2)](../../20261211-conformal-locality/horizon/algebra.md)和各自输入。全篇只在一枚实际切线上工作。$\delta\downarrow0$，$B_\delta$ 将 $(u,v,y)$ 送到 $(\delta u,\delta^{-1}v,y)$。令 $h=h_\delta\downarrow0$，**不限制** $h^2/\delta$。$q\in\mathbb R$ 固定，取零时面上
$$
            S_\delta=\{|x|<D h,\ |y-q|<D h\}
$$
中的有界乘法 $F_\delta$，$\|F_\delta\|\le1$，$E_\pi F_\delta=0$。

## 极限可作用的谱

记 $\widehat F_\delta=B_\delta F_\delta B_\delta^*$。对任意弱算子聚点 $F$，
$$
 \boxed{\begin{gathered}
          [F,e^{iH_f}]=0\quad(f\text{ 有界实 Borel}),\qquad
          F\Omega=F^*\Omega=0,\\
          F=P(q) F P(q),\qquad
          P(q)=\mathbf1_{\{b>0,\ q\in\operatorname{supp}\lambda\}} .
 \end{gathered}}                                                     \tag{1}
$$
这里 $\lambda$ 是带回质心的概率，故第二行是对**实际横坐标**的支撑测试。相同结论允许 $q_\delta\to q$。固定 $h,\delta$ 时 $F_\delta$ 只要求读该片，可读更小的资料。

证明。先作一次源上的平移，将 $\widehat F_\delta$ 送到 $u$ 更负的位置，平移量为 $-L\delta h$，$L>2D+2$。共轭后的 $A_\delta$ 与原族有同一弱聚点。支撑满足
$$
      0<-u<(L+D)\delta h,\quad |v|<D h/\delta,\quad |y-q|<D h .
$$
对任一固定光滑 $0\le f\le1$，设其在 $q$ 的半径 $\ell>0$ 邻域内为零。取
$$
       d=\frac{\ell^2}{32(L+D)\delta h},\qquad
       g=(D+1)h/\delta,\qquad r=d f-g .
$$
则 $A_\delta\in M_r$。事实上右楔剖面的几何要求
$$
              v+\frac{(y-z)^2}{-2u}>r(z)
                      \quad\text{对一切 } z .
$$
$f(z)=0$ 时由 $v>-g$ 足够，其余点满足 $|y-z|\ge\ell/2$，二次项至少为 $4d$。对面上的一般有界乘法，从紧支磁柱和真面网的局域性作有界强闭包即可。$q_\delta\to q$ 时同理。因 $g/d=O_\ell(h^2)$，移动楔定理给 $F$ 与 $H_f$ 的谱投影对易。

用光滑单调逼近及有界函数单调类，可取离 $q$ 一段正距的任意有界 Borel 剖面。又固定 $q$ 时 $H_{\mathbf1_{\{q\}}}=0$，因为内部概率与质心 $Y$ 分开，对每个内部谱点 $\int\lambda(\{q\})\,dY=0$。去掉 $q$ 邻域的截断得第一行的强交换，包含 $b=H_1$。$b$ 的核仅为真空，由中心化即得 $F\Omega=F^*\Omega=0$。

## 缺口周围的代数

固定 $\ell>0$，$E=\{|y-q|\ge\ell\}$。取非负光滑 $s_\delta$，在 $|y-q|\le C_Dh$ 上为 $(D+1)h/\delta$，在 $|y-q|\ge 2C_Dh$ 处为零。$C_D$ 充分大。和上一节相同的二次项比较给 $A_\delta\in M_{-s_\delta}$，此处取片心 $q$，片心缓慢变动时把 $s_\delta$ 同移到 $q_\delta$。于是
$$
       [A_\delta,C]=0\quad(C\in N_E^-=\mathcal J_0 N_E\mathcal J_0)
$$
对充分小的 $\delta$ 成立。确实 $N_E^-\subset M'$ 与 $e^{-iH_{s_\delta}}$ 对易，因 $s_\delta$ 在 $E$ 为零。由支撑代数定理 $N_E^-\Omega$ 稠密于真空与 $\lambda(E)=1$ 的联合空间，故 $F$ 在其上为零，$F^*$ 同样。令 $\ell\downarrow0$ 即得 (1) 第二行。还可在另一方向平移 $u$ 后用对楔得到 $[F,N_E]=0$，本页的压缩结论用一侧已够。

## 任意窄度下的总变差

令 $P_\delta^{\rm obs}$ 表只给出 $S_\delta$ 的条件期望。由有界乘法的对偶及弱聚点抽取，任意固定 $\phi,\psi$ 满足
$$
  \limsup_{\delta\downarrow0}
   \left\|P_\delta^{\rm obs}\!
       \left[\overline{B_\delta^*\phi}\, B_\delta^*\psi\right]
                  -\langle\phi,\psi\rangle\right\|_1
           \le 2\|P(q)\phi\|\,\|P(q)\psi\| .                        \tag{2}
$$
因任一上确界为一的测试中心化后至多为二。若一槽只见 $\operatorname{supp}\lambda$ 的 Lebesgue 长度为零的谱，则右边恒零。对每份内部概率，$q$ 落入 $Y+\operatorname{supp}\mu$ 的 $Y$ 集为零集，故可按 Fubini 应用。此时收敛对有界片心一致，由变动片心情形和紧性即得。特别这覆盖位置支撑只有有限点的子空间。

当 $h^2/\delta$ 有界时，[平方根片稿 (1)](../evolution/spot.md)已对全部输入给出零极限。对更大片，(1)–(2) 没有排除支撑有正长度的谱。即使纯原子概率的支撑也可能有正长度。
