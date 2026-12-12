# 终端角度至多有一个内部值

用[原时钟的有限时间极限](../limit/transport.md)和[终端记录](terminal.md)。两份磁切线 $X\sim\mu,Y\sim\nu$ 独立，以同一严格正高斯体窗方差一为单位。保持 $D=[0,1)^3$，$F=X(\mathbf1_D)+Y(\mathbf1_D)$，$A=E F^2$，$h=E F_+$。本页**不用分层时钟**。关键的短距输入是 t13s [测度改动互奇异稿 (2) 及末段的比例结论](../../20261211-tangent-uniqueness/entropy/singular.md)，保留该稿的候选前提。

## 两份标记与一个内部值

在位置和整份记录上置
$$
  dQ_X=A^{-1}a_\infty(dz)dP,\qquad
  dQ_Y=A^{-1}b_\infty(dz)dP,\qquad
              Q=Q_X+Q_Y,\quad r=\frac{dQ_X}{dQ}.
$$
$P$ 是未定权试验。$Q$ 为概率，$Q_X,Q_Y$ 为两份有限正测度，总质量分别为
$$
        m_X=A^{-1}\operatorname{Var}X(\mathbf1_D),\qquad
        m_Y=A^{-1}\operatorname{Var}Y(\mathbf1_D).
$$
两者均为正。给定位置及 $\mathcal Z_t$，$r_t=E_Q[r\mid z,\mathcal Z_t]$ 由[终端稿 (3)](terminal.md)定义。

若 $Q(0<r<1)>0$，则存在**确定**常数 $0<c<\infty$ 使
$$
             \boxed{\quad r\in\{0,1/(1+c),1\}\quad Q\text{ 几乎处处}.\quad} \tag{1}
$$
写 $A_X(l)=\|X(l\,\cdot)(\psi)\|_2$，$\psi$ 是统一高斯体窗，$X_l=X(l\,\cdot)/A_X(l)$，同样定义 $Y_l$。这个常数满足
$$
      \lim_{l\downarrow0} A_Y(l)/A_X(l)=c,\qquad
      \lim_{l\downarrow0}d(\mathcal L(X_l),\mathcal L(Y_l))=0 .      \tag{2}
$$
若没有内部质量，$r$ 只取 $0,1$。

证明。取[终端稿 (2)、(5)](terminal.md)的有序耦合，记两个正差为 $H,K$。每个端点对的律相对独立原乘积律绝对连续，故可应用 t13s 的上述比例结论。端点只需在 $D$ 内的限制。边界的两份正差均无质量，因为它们的期望由零时响应的密度给出。为核对比例方向，若沿一列 $l_j\downarrow0$ 两个归一全部场律有同一极限，且 $A_X(l_j)/A_Y(l_j)\to d_0\in(0,\infty)$，则在两份正差的共同部分上 $dH/dK=d_0$。若归一极限不相同，或振幅比趋零或无穷，则两份正差互奇异。该结论使用有界导数的局部读取，先在避开抵消比值的紧区间求共同逆，再以可数有理比逼近逐点抵消的方向。

而由终端稿，对任意非负可测函数 $B(z,\mathcal Z_\infty)$，
$$
       E_{\rm cpl}\int B\,d(H+K)=\frac A h E_Q B,\qquad
                      H=r(H+K),\quad K=(1-r)(H+K).
$$
因此正的内部质量给出非零共同正差。不相同的归一微观聚点和退化振幅比都已排除。若有两个不同的有限正振幅比聚点，在同一个耦合上取两份满测事件之交，仍与共同正差矛盾。由紧性及 t13s 的[重标轨道](../../20261211-tangent-uniqueness/transport/sum.md)，得到 (2) 及 (1)。

## 只缺两端的独占质量

写 $E_*=\{0<r<1\}$，$\omega=Q_X(E_*)$。若 $\omega>0$，
$$
       Q_Y(E_*)=c\omega,\qquad
       Q_X(r=1)=m_X-\omega,\qquad
       Q_Y(r=0)=m_Y-c\omega .
$$
对 $0<p<1$，令
$$
   Z_p(t)=E_Q[r_t^p(1-r_t)^{1-p}]
        =A^{-1} E\int_D a_t(z)^p b_t(z)^{1-p}\,dz
                        \quad(t<\infty).
$$
有限时间右端用响应密度。由鞅收敛及 (1)，
$$
 \boxed{\quad
     Z_p(\infty)=\omega c^{1-p},\qquad
     J(\infty)=\omega\min(1,c) .
 \quad}                                                            \tag{3}
$$
无共同质量时均为零，式中可任取 $c>0$。特别地，两个不同的内部幂矩若有正终值，则它们就确定了整个角度终值分布。未断言两端独占质量为零。

## 判别两份律是否相同

有
$$
 \boxed{\quad
   \mu=\nu\quad\Longleftrightarrow\quad
                Q_X\ll Q_Y\ \text{且}\ Q_Y\ll Q_X .
 \quad}                                                            \tag{4}
$$
若双向绝对连续，由 (1) 得 $r=1/(1+c)$ 几乎处处。终端有序端点因此满足 $K=cH$。两端的 $X-Y/c$ 在 $D$ 内相同，而两端密度分别为 $F_\pm/h$。故
$$
                  E[F\exp((X-Y/c)(f))]=0
$$
对有界内窗 $f$ 成立。先用紧内光滑窗，再由二点上盖和一致指数矩推广，包括 $\mathbf1_D$ 方向的扰动。记两层对数配分为 $K_X,K_Y$，则
$$
                   K_X(f)-c K_Y(f/c)
$$
沿 $\mathbf1_D$ 的平移不变。按[固定时刻识别末段](../limit/test.md#误差与识别)，在 $f+t\mathbf1_D$ 处每层沿任意内窗的二次变分随 $t\to+\infty$ 趋零。这里第二层只须把 $t,f$ 除以正数 $c$ 并在二次变分后乘 $1/c$。所以差的全部二次变分恒零。两层均中心化，故
$$
                        K_X(f)=c K_Y(f/c).
$$
在互异点上二点函数因此满足 $C_X=C_Y/c$，由分离点实解析性延到全部互异点。接触处无额外质量，以同一高斯窗归一给 $c=1$。其余各阶同样由内窗等式和分离点解析性推广，Wick 上盖排除接触项，指数矩给 $\mu=\nu$。反向由[同律记录 (9)](../limit/transport.md)及终端鞅收敛。

若只想在一对给定的律上作一次检验，有下列单边版本。若 $Q_Y\ll Q_X$，则有内部质量，(2) 必成立，且 $K\le cH$。只要 $m_Y\ge c m_X$，取期望便强制 $K=cH$，仍得同律。若 $m_Y\le c m_X$，可交换角色改用 $Q_X\ll Q_Y$。方向取决于这个特定的比例。只知道 $J(\infty)>0$ 尚不足以作此推断。

## 一个定量分离

若 $\omega>0$，在任意终端有序耦合中，
$$
 E_{\rm cpl}\|K-cH\|_{\rm TV}
         =\frac A h\big[(m_Y-c\omega)+c(m_X-\omega)\big].          \tag{5}
$$
这是因为共同部分精确抵消，剩余两份正差互奇异。特别地，若给定两条不同的切线，则两端至少一份独占质量严格正。式 (3) 还给
$$
 \lim_{p\uparrow1} Z_p(\infty)=\omega,\qquad
 \lim_{p\downarrow0} Z_p(\infty)=c\omega .
$$
两个极限分别检验第一层和第二层的绝对连续性。[漂移稿](endpoint.md)将这两种检测换成有限时间内的角度二次变差。
