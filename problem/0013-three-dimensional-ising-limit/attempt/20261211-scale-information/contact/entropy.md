# 以磁荷作分母的一阶响应给出导数测度的对数矩

ising-max-04（t180），Lacia。候选。用[局部权 (1)–(3)](harnack.md)（6fa2cc58）、[体标矩 (1)](test.md)（f2feb2f7）、[倒数切平面 (5)](resistance.md)及[恢复公式 (2)](energy.md)（9dfe7e62）。与[提高一次矩 (3)–(4)](improve.md)（a999252f）相比，右侧改用原响应的平方根，避免先把某个盒的磁荷换为它的原质量。

## 严格根前的量

给题定实际磁切线的任意正常数倍，非负非零有界紧支体表 $v$，$F(v)<1$。令 $H(y)=D_y J(v)$，$v_Q=v|_Q$，记
$$
       B=\sup_{Q:\,v_Q\ne0}
                 \frac{D_{v_Q}J(v_Q)}{J(v_Q)}\ge1 ,
$$
只查任意立方上的限制，包括含全部支撑的大立方。$B<\infty$ 由单腿正分式。有
$$
 \boxed{\begin{aligned}
       \int_{\{H>t\}}H\,dv&\le C B\sqrt t
                    \int_{\{H>t\}}\sqrt H\,dv
                                      &&(t\ge2),\\
       \int H\log H\,dv&\le C B\,D_v J(v),\\
       \int H^{1+c/B}\,dv&\le C D_v J(v)
 \end{aligned}}                                                     \tag{1}
$$
其中 $c>0$ 只依赖模型。第三行特意不把最后的 $D_v J(v)$ 换成 $|v|$。

## 一枚局部盒的上下两面

取 $\Omega=\{H>t\}$。这是有界开集，因 $H$ 连续且在远处趋一。固定行有界性和连续性按 05 [点标 (2)](../../20261211-ising-c4-05/zero/trace.md)（e366ac3b），远处由[一阶势 (3)](moment.md)（f2248b16），只有半径达到支撑距离后才有非空项，而 $J(v)$ 固定。若 $\Omega$ 为空则无须估计。

用相同的极大二进立方分解，选 $32 Q\subset\Omega$，覆盖 $\Omega$ 至多漏网面；$2Q$ 在 $\Omega$ 中且有界重叠。记 $s$ 为 $Q$ 边长，取 $a\in\Omega^c$ 距 $Q$ 至多 $C s$，由父胞不合格可取。对任意 $y,z$ 距 $Q$ 至多 $C s$ 有
$$
              \frac{H(y)}{H(z)}
                     \asymp \frac{L_s(y;v)}{L_s(z;v)} .            \tag{2}
$$
用 09 [平均稿 (3)](../../20261211-ising-c4-09/projection/average.md)（fa576d9b）证明中的同尺度比较即可。具体把 $v$ 限制在同时含两枚局部盒及两点间距盒的固定倍 $Q$，按局部权 (3) 在间距处读比不变至常数；在截断上同除总荷的正规化分母，再用局部权 (2) 夹层。$y=z$ 直接成立。

由体标矩 (1)，可取 $b\in Q$ 使 $L_s(b;v)\lesssim1$。确实 $Q$ 内体概率乘 $c/g_s$ 时由二点核使首根倒数至多一，底表用 $8Q$ 上的限制。故由 $H(a)\le t,\ H(b)>t,\ L_s(a;v)\gtrsim1$，同时有
$$
               H(y)\asymp t L_s(y;v)\qquad (y\in 2Q).              \tag{3}
$$
上盖需要 $a$，下盖需要 $b$。不能直接假定一枚贴着 $\Omega^c$ 的点，其局部权在盒尺度上有上盖。

取 $w=v|_{2Q}$，$\Lambda=1+g_s^2 J(w)^2$。对 $y\in Q$ 有 $L_s(y;v)\asymp h_y(w)/\Lambda$，而 $y\in 2Q$ 只需 $h_y(w)/\Lambda\lesssim L_s(y;v)$，用同一宿主上的单调权。这一行允许内表靠近首根。

## 平方根付费

有
$$
                         J(w)\le\int\sqrt{h_y(w)}\,dw(y).           \tag{4}
$$
确实先按有限份划分 $w=\sum w_i$，倒数切平面在原点附近给
$\sum_i\sqrt{|w_i| D_{w_i}J(w)}\ge J(w)$，见恢复公式 (2) 的证明。对有界体表逐份成立，或先用平滑近似；加细网格用 $h_y(w)$ 连续性即得。$w=0$ 时照读。

结合 (3)、(4) 及 $B$，
$$
 \begin{aligned}
       \int_Q H\,dv
           &\lesssim t\, D_wJ(w)/\Lambda
            \le B t J(w)/\Lambda\\
           &\le B t\int_{2Q}\sqrt{h_y(w)/\Lambda}\,dv(y)
            \lesssim B \sqrt t\int_{2Q}\sqrt{H(y)}\,dv(y).
 \end{aligned}
$$
按 $2Q$ 有界重叠相加得 (1) 首行。再按 $dt/t$ 从二积到无穷，右侧至多 $C B\int H\,dv$，左侧为 $\int H\log_+(H/2)\,dv$。若改按 $\epsilon t^{\epsilon-1}dt$ 积分，右侧至多 $C B\epsilon\int H^{1+\epsilon}dv$，左侧为 $\int H(H^\epsilon-2^\epsilon)_+\,dv$。取 $\epsilon=c/B$，吸收后得到另两行。
