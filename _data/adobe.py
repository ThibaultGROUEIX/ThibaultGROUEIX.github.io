class AttentionLayer(nn.Module):
    def __init__(self, dim, num_heads=8, qkv_bias=False, qk_scale=None, attn_drop=0., proj_drop=0.):
        super().__init__()
        self.num_heads = num_heads
        head_dim = dim // num_heads
        self.scale = qk_scale or head_dim ** -0.5

        self.qkv = nn.Linear(dim, dim * 3, bias=qkv_bias)
        self.attn_drop = nn.Dropout(attn_drop)
        self.proj = nn.Linear(dim, dim)
        self.proj_drop = nn.Dropout(proj_drop)

    def forward(self, x):
        B, N, C = x.shape
        qkv = self.qkv(x).reshape(B, N, 3, self.num_heads, C // self.num_heads).permute(2, 0, 3, 1, 4)
        q, k, v = qkv[0], qkv[1], qkv[2]
        attn = (q @ k.transpose(-2, -1)) * self.scale
        attn = attn.softmax(dim=-1)
        attn = self.attn_drop(attn)
        x = (attn @ v).transpose(1, 2).reshape(B, N, C)
        x = self.proj(x)
        x = self.proj_drop(x)
        return x


class DiffusionLoss(nn.Module):
    def __init__(self, beta_start=1e-4, beta_end=0.02, timesteps=1000):
        super().__init__()
        self.beta_start = beta_start
        self.beta_end = beta_end
        self.timesteps = timesteps
        self.beta = torch.linspace(beta_start, beta_end, timesteps)

    def forward(self, x_0, x_t, t):
        noise = torch.randn_like(x_0)
        t = scheduler.sample_timesteps(batch_size)
        x_t = scheduler.add_noise(x_0, noise, t)
        pred = model(x_t, t, condition)

        if self.type == "epsilon":
            loss = F.mse_loss(pred, noise)
        elif self.type == "x_0":
            loss = F.mse_loss(pred, x_0)
        elif self.type == "velocity":
            loss = F.mse_loss(pred, x_t)
        else:
            raise ValueError(f"Invalid type: {self.type}")
        return x_t


class scheduler():
    def __init__(self, beta_start=1e-4, beta_end=0.02, timesteps=1000):
        self.beta_start = beta_start
        self.beta_end = beta_end
        self.timesteps = timesteps
        self.beta = torch.linspace(beta_start, beta_end, timesteps)

    def sample_timesteps(self, batch_size):
        return torch.randint(0, self.timesteps, (batch_size,))

    def add_noise(self, x_0, noise, t):
        return x_0 * torch.sqrt(1 - self.beta[t]) + noise * torch.sqrt(self.beta[t])
