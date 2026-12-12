# 远隔多窗的全系数双侧比较

沿用[原格单步差分](retreat.md)及[一盒多窗 (1)](saddle.md)。仍为同一三维临界原格的推导，所用上游保留候选状态。两侧各给有限多枚非负、非零光滑紧支体窗。允许每枚任意多次重复，阈值对全部多重指标一致。

## 形式幂级数序

两侧按同一高斯探针的方差单位，分别写 $X_s(z),Y_s(w)$，即[一盒稿](saddle.md)中的多变量窗和。用 $M_f(z),H_f(z),J_f(z)$ 及 $M_g(w),H_g(w),J_g(w)$ 记两边的单盒量。写
$$
      M_n(z,w)=E\exp(\mathrm i X_s(z)+\mathrm i\tau_{n e_1}Y_s(w)),
           \qquad L_n=\log\frac{M_f M_g}{M_n}.
$$
这里 $\tau_{n e_1}$ 把第二盒所有窗同时沿第一轴平移原格 $n$ 步。$K=K_n$、$\delta K=K_n-K_{n+1}$、$k=n/s$ 如[单步稿](retreat.md)。记
$$
        X_*=K J_f(z) J_g(w),\qquad
        R(x)=\frac{x}{1-x},\qquad
        P(x)=-\log(1-x).
$$
$\preceq$ 表每个 Taylor 系数均不大于。存在 $s_0,k_0,C,\eta>0$ 只依窗表，使 $s\ge s_0,k\ge k_0$ 时，$\epsilon=Ck^{-\eta}<1/2$ 且
$$
 \boxed{\begin{aligned}
  P((1-\epsilon)X_*)&\preceq L_n\preceq P((1+\epsilon)X_*),\\
  R((1-\epsilon)X_*)&\preceq \frac{K}{\delta K}(L_n-L_{n+1})
                                  \preceq R((1+\epsilon)X_*).
 \end{aligned}}                                                    \tag{1}
$$
两式都同时比较整个级数。不能将右侧的 $1+\epsilon$ 从 $P,R$ 的自变量中提到函数外。

## 解析误差与正系数

采用[单步稿 (4)–(5)][step]的奇奇、偶偶分解，先在各自的固定大多圆盘上应用同一证明。只在各盒将一枚指数换成有限组模板的线性组合，Wick 界和投影的一次范数上盖仍一致。置
$$
          1-\frac{M_n}{M_f M_g}= O_n+E_n
$$
其中 $O_n$ 两侧总次数均奇，$E_n$ 均偶且各侧非零。具体写作
$$
   O_n=\frac{E[\sin X_s(z)\sin(\tau_{n e_1} Y_s(w))]}{M_f M_g},
   \qquad
   E_n=-\frac{\operatorname{Cov}(\cos X_s(z),\cos(\tau_{n e_1}Y_s(w)))}
                 {M_f M_g}.
$$
对解析误差先按第一盒再按第二盒应用[一盒稿 (1)][saddle]的第一行。第一步取系数后的函数在第二盒大多圆盘仍解析，其上界正是第一步的系数界。两次给出 $W_f(\alpha)W_g(\beta)$ 乘原误差。奇奇项用该稿第二行，偶偶项用第三行，得
$$
 \begin{aligned}
    |O_n-X_*|_c &\preceq e X_*,
   &|E_n|_c&\preceq e X_*^2,\\
    |K\delta O_n/\delta K-X_*|_c&\preceq e X_*,
   &|K\delta E_n/\delta K|_c&\preceq e X_*^2 .                     \tag{2}
 \end{aligned}
$$
$|\cdot|_c$ 是逐系数绝对值，$e=C'k^{-\eta}$。第一行对 $O_{n+1},E_{n+1}$ 也成立，因 $\delta K/K\lesssim 1/n$，可缩小 $\eta$ 并增大常数。这里仅用 (2) 中的误差上盖，不要求 $E_n$ 本身定号。

## 带号余项的代数

设 $A=O+E$，$D=O'+E'$ 分别满足 (2) 形式的界，即两份奇项离 $X_*$ 各至多 $e X_*$，两份偶项的模各至多 $e X_*^2$。取 $b=2e$、$a=1-4e$、$d=1+4e$，$e$ 充分小。则
$$
  A-(a+b)X_*+ab X_*^2\succeq0,\qquad
  D\succeq aX_*(1-bX_*).
$$
所以 $D/(1-A)\succeq R(aX_*)$。为避免拿负系数直接相乘，先把
$$
      \frac{D}{(1-aX_*)(1-bX_*)}
$$
按第二式消去 $1-bX_*$，其余项均非负；再乘以比值为
$$
  \frac{A-(a+b)X_*+abX_*^2}{(1-aX_*)(1-bX_*)}
$$
的几何级数。上盖则将 $A,D$ 的模均换成 $Q=(1+e)X_*+e X_*^2$，有 $D/(1-A)\preceq R(Q)\preceq R(dX_*)$。末项由一元幂级数 $1/(1-(1+e)x-e x^2)$ 的系数按二阶递推至多 $d^j$，再代入 $x=X_*$。

取 $A=O_{n+1}+E_{n+1}+t(\delta O_n+\delta E_n)$、$D=K(\delta O_n+\delta E_n)/\delta K$，沿 $0\le t\le1$ 积分即得 (1) 第二行。对第一行，令 $A=D=t(O_n+E_n)$，把比较变量改为 $t X_*$ 时偶项的界会多损失 $1/t$，故不作这种代换。改用如下代数。下盖由
$$
  -\log(1-O_n-E_n)
      =P(a X_*)+P(b X_*)+
        P\left(\frac{O_n+E_n-(a+b)X_*+abX_*^2}{(1-aX_*)(1-bX_*)}\right)
$$
直接给出。上盖先换成 $P(Q)$，对一元自变量 $x$ 有
$$
       x\frac d{dx}P((1+e)x+e x^2)
             =\frac{(1+e)x+2e x^2}{1-(1+e)x-e x^2}
                    \preceq R(dx)
$$
由同一递推及 $(1+e)d+2e\le d^2$ 得到。逐项积分后代入 $X_*$。取 $\epsilon=4e$ 即完成。

## 推论

* 只要两盒各至少一槽、合计偶数，混合交替累积量随 $n\mapsto n+1$ 严格减小。两侧总次数均奇时用 $R$ 的一次项，均偶时用二次项及[一盒稿 (1)][saddle]。对同一有限窗表，所需的原格间距门槛不因槽数增长。
* 对任意两盒的非负非零系数组合，第一枚联合根随该单步操作严格推迟，且阈值仍一致。确实把两盒分别定到各自首根，所成的正组合属于紧的窗族。[单步稿 (6)][step]及两盒解析估计对这种紧族一致，即可用该稿 (2)。
* 格极限后，在任意一枚实际切线上，沿轴远移的每一项也有严格负的距离导数。固定充分大的物理间距 $l$，在同一格宽列上对 $ls\le n<(l+h)s$ 累加 (1) 第二行。固定每个多重指标，用[单步稿 (3)][step] 的二点差下盖和 $K_n\gtrsim_l1$，以及[一盒稿 (1)][saddle]在固定次数的统一下界，传到切线得到至少 $c_l h$ 的下降，$0<h<1$。平移光滑窗的磁矩可求导，由测试函数的差商收敛及 Wick 界即可。

本估计不改变各盒内部的尺寸或相对布局。尚不知能否把两盒间的统一比较推到整格的共同膨胀。

[step]: retreat.md
[saddle]: saddle.md
