# 从子窗法向恢复首根磁荷的候选推导

`ising-c4-01` · Lacia。账号切换时的续接稿。关键计算已展开，尚未独立核验。使用[块矩阵 (5)](../rank/block.md)、[压强预算 (5)–(6)](budget.md)与[小侧无原子](silent.md)。本页处理 $f=d+h$，两窗同在固定盒内，$F(f)=1$，$F(h)\le1-\kappa$，$G(h,d)\le C$，$\alpha(h)=D_h F(f)\ge\kappa>0$。无需 $G(h,h)$ 或 $G(d,d)$ 有界。若有[单流试验 (4)](ghost.md)同型的正概率双流事件使删域 $D$ 满足 $G_D(h,d)\le\eta_\kappa$，则目标为 $J(t f)$ 在一的留数有统一正下界，排除[无原子列](silent.md)。这里的 $h$ 可以是许多胞的并。若 $F(h)$ 也趋一，下文尚未处理。

## 按齐次项中子窗次数的比例选取

先在[二元多项式](../rank/block.md#二元实稳定近似)的有限矩阵上。令 $T$ 为取 $d,h$ 两块的矩阵，$P$ 投影至 $h$ 块，$H=PTP$ 视为该块上的算子，$Q=PT(I-P)$。写
$$
   \|T\|\le1,\quad \|H\|\le1-\kappa,\quad
      L=\|Q\|_{\rm HS}^2=G(h,d).
$$
令 $p(z,w)$ 为 $-\log\det(I-T\operatorname{diag}(z,w))$ 减去两块各自的负对数，$p_{n,k}=[z^{n-k}w^k]p$。取 $\Pi=\mathbf1_{[1-\kappa/2,1]}(T)$，令
$$
   A(\delta)=\delta P T(I-(1-\delta)T)^{-1}\Pi P,
       \qquad 0<\delta<1/2 .
$$
其特征值记 $\theta_j\in[0,1]$。有 $\dot A=\delta\partial_\delta A\succeq0$ 及
$$
  \operatorname{Tr} A(\delta)\le\operatorname{Tr}P\Pi P
            \le4L/\kappa^2,\qquad
   \int_0^{1/2}\operatorname{Tr}\dot A\,d\delta/\delta
            \le4L/\kappa^2 .
$$
确实对 $Tv=\lambda v$ 的高谱向量有 $(\lambda-H)Pv=Q(I-P)v$，再对正交基求和即可。

固定光滑 $\chi,\psi$ 分别紧支于 $(1,2)$ 与 $(0,\infty)$，记 $C_\chi=\int\chi(r)e^{-r}\,dr/r$。关键候选式为
$$
 \boxed{\quad
   \sum_{n,k}p_{n,k}(1-\delta)^n\chi(n\delta)\psi(k/n)
     = C_\chi\sum_j\psi(\theta_j)
               +O_{\kappa,\chi,\psi}(\delta L+\operatorname{Tr}\dot A).
 \quad}                                                            \tag{1}
$$
因此误差可在全部对数尺度一次付清。这里保留两个变量，单用正实倾斜会损失对数级的因子。

### Fourier 计算

置 $t=1-\delta$，$z=t e^{-i\delta u}$，$w=t e^{-i\delta v}$，$a=(1-z)/\delta$，$b=(1-w)/\delta$，$r=b-a$，$N=2+|u|+|v|$。则 $\Re a,\Re b\ge1$，$|a-1|\le |u|$，$|a-1-iu|\le C\delta N^2$，$b$ 亦然。设
$$
   Y=\delta P T(I-zT)^{-1}P,\quad Y_0=\delta H(I-zH)^{-1},
           \qquad B=A(\delta)/a .
$$
有
$$
         \|Y-Y_0-B\|_1
                \le C_\kappa N(\delta L+\operatorname{Tr}\dot A),    \tag{2}
$$
下标一表迹范数。为证，记 $R_H=(I-zH)^{-1}$，则
$$
 Y-Y_0=\delta z R_H Q(I-P)(I-zT)^{-1}(I-P)Q^*R_H .
$$
低于 $1-\kappa/2$ 的谱上，$1-\lambda\le |1-z\lambda|+|1-z|\le N|1-z\lambda|$，故低谱项迹范数至多 $C_\kappa\delta N L$。高谱项逐向量使用
$$
      R_H Q(I-P)v=z^{-1}[I-(1-z\lambda)R_H]Pv .
$$
展开后主项为 $\delta\lambda(1-z\lambda)^{-1}Pv(Pv)^*$，其余迹范数之和至多 $C_\kappa\delta L$。这里右因子使用相同 $z$ 的代数转置，特征基取实。把主项中的 $\delta\lambda/(1-\lambda+a\delta\lambda)$ 换为 $\delta\lambda/[a(1-\lambda+\delta\lambda)]$，误差至多
$$
        |u|\,\delta\lambda(1-\lambda)/(1-\lambda+\delta\lambda)^2 ,
$$
正是 $\dot A$ 的权，得 (2)。

置 $\Phi(Y)=Y(I+rY)^{-1}$。由换 $h$ 块参数的逆矩阵公式，
$$
    \delta\partial_w p(z,w)
          =\operatorname{Tr}(\Phi(Y)-\Phi(Y_0)).
$$
$\Phi(Y)=\delta P T(I-\operatorname{diag}(z,w)T)^{-1}P$ 的范数至多一，$Y_0$ 对应的式子也成立。于是 $(I+rY)^{-1}=I-r\Phi(Y)$ 范数至多 $1+|r|$。对 $B$ 用 $\Re((1-\theta)a+\theta b)\ge1$ 亦得同型上界。由
$$
  \Phi(Y)-\Phi(Y_0)=(I+rY)^{-1}(Y-Y_0)(I+rY_0)^{-1}
$$
可将右边换为 $\Phi(B)$，迹范数误差至多 $C_\kappa N^C(\delta L+\operatorname{Tr}\dot A)$。具体地中项用 (2)，右因子与恒等相差 $O_\kappa(N^2\delta)$，左因子用逆矩阵差和 $Y-B=Y_0+(Y-Y_0-B)$，分别付 $\|Y_0\|\|B\|_1$ 与 (2) 乘 $\|B\|$。再乘 $w$、替换 $a,b$，得
$$
  \delta w\partial_w p(z,w)
      =\sum_j\frac{\theta_j}{1+i(1-\theta_j)u+i\theta_j v}
             +O_\kappa(N^C(\delta L+\operatorname{Tr}\dot A)).
$$
左边是点 $(\delta(n-k),\delta k)$ 上权 $\delta k t^n p_{n,k}$ 的 Fourier 变换。右边主项是沿 $(r(1-\theta_j),r\theta_j)$ 的 $\theta_j e^{-r}dr$。对光滑紧支试验 $\chi(x+y)\psi(y/(x+y))/y$ 作 Fourier 反演，因支撑避开 $y=0$ 与 $x+y=0$，误差可积，得 (1)。

## 用在压强删差

取 $0\le\psi\le1$，在 $[\kappa/2,1]$ 上为一，$[0,\kappa/4]$ 上为零。$\chi\ge0$ 非零。全图若 $F(f)=1$ 且 $\alpha(h)\ge\kappa$，顶部单位特征向量 $v$ 满足 $\|Pv\|^2\ge\kappa$，故 $A(\delta)$ 至少有一枚 $\theta_j\ge\kappa$。亦可不用向量，因凸性有 $F(tf+(2\delta/\kappa)h)>1$，故 $Y$ 在 $z=t$ 有正特征值大于 $\kappa/2$，低谱的算子范数误差为 $O_\kappa(\delta)$，缩小试验门槛即可。在 $D$ 上只要 $G_D(h,d)\le\eta_\kappa$ 足够小，全部 $\theta_j$ 至多 $4\eta_\kappa/\kappa^2<\kappa/4$。删图的 $\|H\|$ 与 $\|T\|$ 仍有相同上盖。

用 $\delta\in[\delta_0,1/2]$，将两图 (1) 相减，乘 $(1-2\delta_0/\delta)_+$ 并按 $d\delta/\delta$ 积分。对固定 $\delta_0$ 只用有限系数，先撤二元多项式近似。两枚原图倒根可能在逼近时有微小误差，可先同除以趋一的常数使全谱至多一，选定 $\delta_0$ 后用上述严格凸性试验，$\kappa$ 的各门槛略留余量。此后删差所有系数非负，由[预算稿 (4)](budget.md)。两块自身项被 $\psi$ 或混合差丢掉，只使下界减小。在 $\chi(n\delta)$ 支撑上 $(1-2\delta_0/\delta)_+\le(1-\delta_0)^n$，且
$$
      \int\chi(n\delta)(1-\delta)^n\,d\delta/\delta\le C_\chi.
$$
遂由 (1) 得完整删差
$$
      b_D((1-\delta_0)f)\ge\log(1/\delta_0)-C_{\kappa,L}.           \tag{3}
$$
传回原格可先固定 $\delta_0$ 再取近似，使用同一凸性试验。若成功事件有正概率，由[预算稿 (5)–(6)](budget.md)用一枚有界密度探针及一枚远端，前者磁化至多 $C/\delta_0$，故后者除以参考二点后至少 $c/\delta_0$。再按[远端传递](escape.md#根上的归一-rayleigh-下盖)送远即给 $J((1-\delta_0) f)\ge c/\delta_0$，与[无原子稿](silent.md)矛盾。常数依赖成功事件与探针。远端取无穷时应保留 $G(0,y)$ 因子至最后相消。

## 续接

* 先核 (1)–(3) 和传递。对跨壁互能近对角一致小的 $h,d$，预期可用[单流试验](ghost.md)只控制远对的 $G_D(h,d)$。若小球质量不一致小，可在试验标记端先丢掉极少质量的坏点，见 09 端[门槛试验](../../20261211-ising-c4-09/coefficient/threshold.md)。
* 这先处理任一固定分块 $h$ 首根有余量且负担固定正比例法向的情形。若活动法向都在更细的近首根强胞，尚需多尺度选取。与[薄团](../audit/packet.md)及[径向分区](../audit/radial.md)衔接。若 $G(h,f)$ 本身统一有界，(2) 可简化，低谱直接用线性迹抵消，$F(h)$ 的余量不必预设，删图事件改用 $F_D(h)$ 足够小。
